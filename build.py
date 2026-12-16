#!/usr/bin/env python3
"""Static site generator for brodski.name.

Single source of truth: data/*.yaml (projects, skills, talks, education, site)
and pages/*.md (per-direction narrative). Every direction page is a filtered
view of the same data, so a visitor looking for one technology only sees the
work relevant to it.

Usage: python build.py  ->  _site/
"""
from __future__ import annotations

import datetime as _dt
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent
DATA, PAGES, TEMPLATES, STATIC, OUT = (
    ROOT / "data", ROOT / "pages", ROOT / "templates", ROOT / "static", ROOT / "_site")
YEAR_NOW = _dt.date.today().year
TIMELINE_START = 1997

# --------------------------------------------------------------------------- load


def load_yaml(name: str):
    with open(DATA / f"{name}.yaml", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


FRONT = re.compile(r"^---[ \t]*\n(.*?)^---[ \t]*\n", re.S | re.M)


ASSET_EXT = re.compile(r"\.(pdf|svg|css|js|png|jpe?g|ico|txt|xml)$", re.I)


def prefix_url(url: str, prefix: str) -> str:
    """Prefix an in-site path. PDFs and other static files stay at the root."""
    if not prefix or not isinstance(url, str) or not url.startswith("/") or url.startswith("//"):
        return url
    path = url.split("#", 1)[0].split("?", 1)[0]
    if ASSET_EXT.search(path) or url == prefix or url.startswith(prefix + "/"):
        return url
    return prefix + url


def prefix_html_links(html: str, prefix: str) -> str:
    if not prefix:
        return html

    def repl(match: re.Match) -> str:
        quote, url = match.group(1), match.group(2)
        return f"href={quote}{prefix_url(url, prefix)}{quote}"

    return re.sub(r"""href=(["'])([^"']+)\1""", repl, html)


def localize_links(obj, prefix: str):
    if isinstance(obj, dict):
        return {k: localize_links(v, prefix) for k, v in obj.items()}
    if isinstance(obj, list):
        return [localize_links(v, prefix) for v in obj]
    if isinstance(obj, str):
        return prefix_url(obj, prefix)
    return obj


def deep_merge(base, extra):
    """Overlay extra onto base. Lists in extra replace the base list."""
    if isinstance(base, dict) and isinstance(extra, dict):
        merged = dict(base)
        for key, value in extra.items():
            merged[key] = deep_merge(merged[key], value) if key in merged else value
        return merged
    return extra


def load_overlay(name: str):
    path = DATA / "de" / f"{name}.yaml"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def merge_site(site: dict, overlay: dict | None) -> dict:
    if not overlay:
        return site
    rest = {k: v for k, v in overlay.items() if k != "directions"}
    out = deep_merge({k: v for k, v in site.items() if k != "directions"}, rest)
    by_slug = {d["slug"]: d for d in (overlay.get("directions") or []) if "slug" in d}
    out["directions"] = [deep_merge(d, by_slug[d["slug"]]) if d["slug"] in by_slug else d
                         for d in site["directions"]]
    return out


def merge_rows(rows: list[dict], overlays: list[dict] | None, key: str = "id") -> list[dict]:
    if not overlays:
        return rows
    by_key = {row[key]: row for row in overlays if key in row}
    return [deep_merge(row, by_key[row[key]]) if row.get(key) in by_key else row for row in rows]


def merge_talks(talks: list[dict], overlays: list[dict] | None) -> list[dict]:
    if not overlays:
        return talks
    by_key = {(row.get("date"), row.get("match_title")): row for row in overlays}
    merged = []
    for talk in talks:
        extra = by_key.get((talk.get("date"), talk.get("title")))
        if not extra:
            merged.append(talk)
            continue
        extra = {k: v for k, v in extra.items() if k != "match_title"}
        merged.append(deep_merge(talk, extra))
    return merged


def translate_skills(groups: list[dict], names: dict | None) -> list[dict]:
    if not names:
        return groups
    out = []
    for group in groups:
        items = []
        for skill in group["skills"]:
            copied = dict(skill)
            copied["name"] = names.get(skill["name"], skill["name"])
            if skill.get("short"):
                copied["short"] = names.get(skill["short"], skill["short"])
            items.append(copied)
        out.append({"name": names.get(group["name"], group["name"]), "skills": items})
    return out


def load_page(slug: str, lang: str = "en", prefix: str = "") -> dict:
    """pages/<slug>.md, or pages/<lang>/<slug>.md: YAML front matter + markdown body."""
    path = PAGES / f"{slug}.md"
    if lang != "en":
        translated = PAGES / lang / f"{slug}.md"
        if translated.exists():
            path = translated
    if not path.exists():
        return {"body": ""}
    text = path.read_text(encoding="utf-8")
    m = FRONT.match(text)
    meta, body = (yaml.safe_load(m.group(1)) or {}, text[m.end():]) if m else ({}, text)
    meta["body"] = prefix_html_links(md(body), prefix)
    return meta


MD = markdown.Markdown(extensions=["smarty", "sane_lists", "attr_list"])


def md(text: str) -> str:
    MD.reset()
    return MD.convert(text or "")


# ------------------------------------------------------------------ derived views


def projects_for(projects: list[dict], slug: str) -> list[dict]:
    """Projects tagged with a direction, ranked, with the direction's blurb applied."""
    rows = []
    for p in projects:
        tag = (p.get("directions") or {}).get(slug)
        if tag is None:
            continue
        tag = tag or {}
        q = dict(p)
        q["rank"] = tag.get("rank", 9)
        q["blurb"] = tag.get("blurb") or p.get("summary", "")
        q["highlights"] = tag.get("highlights") or p.get("highlights") or []
        rows.append(q)
    rows.sort(key=lambda r: (r["rank"], -r.get("start", 0)))
    return rows


def skills_for(groups: list[dict], slug: str | None) -> list[dict]:
    out = []
    for g in groups:
        items = [s for s in g["skills"] if slug is None or slug in (s.get("directions") or [])]
        if items:
            out.append({"name": g["name"], "skills": items})
    return out


def talks_for(talks: list[dict], slug: str | None) -> list[dict]:
    return [t for t in talks if slug is None or slug in (t.get("directions") or [])]


# --------------------------------------------------------------------- timeline


def timeline_svg(groups: list[dict], limit: int = 28, label: str = "Skills timeline") -> str:
    """Gantt-style SVG of skills over time. Colours come from CSS classes so the
    chart follows the page theme."""
    skills = [s for g in groups for s in g["skills"]]
    skills.sort(key=lambda s: (-(s.get("level", 3)), s["start"]))
    skills = sorted(skills[:limit], key=lambda s: (s["start"], -(s.get("level", 3))))
    if not skills:
        return ""
    label_w, row_h, pad_top, pad_right = 230, 22, 28, 12
    plot_w = 660
    width = label_w + plot_w + pad_right
    height = pad_top + row_h * len(skills) + 8
    span = YEAR_NOW + 1 - TIMELINE_START

    def x(year: float) -> float:
        return label_w + (year - TIMELINE_START) / span * plot_w

    parts = [f'<svg class="timeline" viewBox="0 0 {width} {height}" role="img" '
             f'aria-label="{esc(label)} {TIMELINE_START}–{YEAR_NOW}">']
    for y in range(2000, YEAR_NOW + 1, 5):
        parts.append(f'<line class="tl-grid" x1="{x(y):.1f}" y1="{pad_top - 6}" '
                     f'x2="{x(y):.1f}" y2="{height - 6}"/>')
        parts.append(f'<text class="tl-year" x="{x(y):.1f}" y="{pad_top - 10}" '
                     f'text-anchor="middle">{y}</text>')
    for i, s in enumerate(skills):
        y0 = pad_top + i * row_h
        end = s.get("end") or (YEAR_NOW + 1)
        x0, x1 = x(s["start"]), x(end)
        lvl = s.get("level", 3)
        label = s.get("short") or s["name"]
        if len(label) > 34:
            label = label[:33].rstrip(" ,:;") + "…"
        parts.append(f'<text class="tl-label" x="{label_w - 8}" y="{y0 + 15}" '
                     f'text-anchor="end">{esc(label)}</text>')
        parts.append(f'<rect class="tl-bar lvl-{lvl}" x="{x0:.1f}" y="{y0 + 4}" '
                     f'width="{max(x1 - x0, 6):.1f}" height="{row_h - 8}" rx="4">'
                     f'<title>{esc(s["name"])}: {s["start"]}–{s.get("end") or "now"}</title></rect>')
    parts.append("</svg>")
    return "\n".join(parts)


def esc(t: str) -> str:
    return (str(t).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# -------------------------------------------------------------------------- build


def page_paths(slug: str) -> tuple[str, str]:
    """English and German absolute paths for one page. slug '' is the hub."""
    if not slug:
        return "/", "/de/"
    return f"/{slug}/", f"/de/{slug}/"


def main() -> int:
    site = load_yaml("site")
    projects = load_yaml("projects")
    skills = load_yaml("skills")
    talks = load_yaml("talks")
    education = load_yaml("education")
    ui_all = load_yaml("ui")

    env = Environment(loader=FileSystemLoader(TEMPLATES),
                      autoescape=select_autoescape(["html"]), trim_blocks=True,
                      lstrip_blocks=True)
    link_prefix = {"": ""}

    def md_for_page(text: str) -> str:
        return prefix_html_links(md(text), link_prefix[""])

    env.filters["md"] = md_for_page

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    (OUT / "CNAME").write_text(site["domain"] + "\n")

    skills_pdf = "cv/boris-brodski-skills.pdf"
    pages_built = 0

    def render(template: str, out: Path, **ctx):
        nonlocal pages_built
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(env.get_template(template).render(**ctx), encoding="utf-8")
        pages_built += 1

    languages = {
        "en": {
            "site": site,
            "projects": projects,
            "talks": talks,
            "education": education,
            "skill_names": None,
            "prefix": "",
        },
        "de": {
            "site": merge_site(site, load_overlay("site")),
            "projects": merge_rows(projects, load_overlay("projects")),
            "talks": merge_talks(talks, load_overlay("talks")),
            "education": deep_merge(education, load_overlay("education") or {}),
            "skill_names": load_overlay("skills") or {},
            "prefix": "/de",
        },
    }

    for lang, pack in languages.items():
        prefix = pack["prefix"]
        link_prefix[""] = prefix
        localized = localize_links(
            {k: pack[k] for k in ("site", "projects", "talks", "education")}, prefix)
        site_l = localized["site"]
        projects_l = localized["projects"]
        talks_l = localized["talks"]
        education_l = localized["education"]
        ui = ui_all[lang]
        common = dict(site=site_l, year=YEAR_NOW, lang=lang, prefix=prefix, ui=ui,
                      home=prefix + "/" if prefix else "/",
                      skills_pdf=skills_pdf if (STATIC / skills_pdf).exists() else None)

        for direction in site_l["directions"]:
            slug = direction["slug"]
            en_path, de_path = page_paths(slug)
            groups = translate_skills(skills_for(skills, slug), pack["skill_names"])
            render("direction.html", (OUT / lang / slug / "index.html") if lang == "de"
                   else (OUT / slug / "index.html"),
                   **common, direction=direction, page=load_page(slug, lang, prefix),
                   projects=projects_for(projects_l, slug), skills=groups,
                   timeline=timeline_svg(groups, limit=18, label=ui["timeline_label"]),
                   talks=talks_for(talks_l, slug),
                   related=[o for o in site_l["directions"] if o["slug"] in (direction.get("related") or [])],
                   en_path=en_path, de_path=de_path,
                   canonical_path=de_path if lang == "de" else en_path)

        featured = [p for p in projects_l if p.get("featured")]
        featured.sort(key=lambda p: p.get("featured_rank", 9))
        en_path, de_path = page_paths("")
        render("index.html", OUT / "de" / "index.html" if lang == "de" else OUT / "index.html",
               **common, page=load_page("index", lang, prefix), featured=featured,
               education=education_l, en_path=en_path, de_path=de_path,
               canonical_path=de_path if lang == "de" else en_path)

        chrono = sorted(projects_l, key=lambda p: (-p.get("start", 0), -(p.get("end") or 9999)))
        groups = translate_skills(skills_for(skills, None), pack["skill_names"])
        en_path, de_path = page_paths("cv")
        render("cv.html", OUT / "de" / "cv" / "index.html" if lang == "de" else OUT / "cv" / "index.html",
               **common, page=load_page("cv", lang, prefix), projects=chrono, skills=groups,
               timeline=timeline_svg(groups, 40, ui["timeline_label"]),
               talks=talks_for(talks_l, None), education=education_l,
               en_path=en_path, de_path=de_path,
               canonical_path=de_path if lang == "de" else en_path)

    en_path, de_path = page_paths("")
    render("404.html", OUT / "404.html", site=site, year=YEAR_NOW, lang="en", prefix="",
           ui=ui_all["en"], ui_de=ui_all["de"], home="/",
           skills_pdf=skills_pdf if (STATIC / skills_pdf).exists() else None,
           en_path=en_path, de_path=de_path, canonical_path="/404.html")

    # Permissive robots.txt: crawlers must be able to fetch pages so they can
    # honour the noindex meta tag. Do not Disallow, and do not publish a sitemap.
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    print(f"built {pages_built} pages -> {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
