---
title: Open source
lead: Everything open-source lives under one roof at openbrod.org — 7-Zip-JBinding since 2007, Stunt, langium-tools, MIG-Ace, Redmine plugins, the xtextcasts.org screencasts, and Torhaus.
description: Boris Brodski — open-source maintainer; 7-Zip-JBinding, Stunt, langium-tools, MIG-Ace, Redmine plugins, xtextcasts.org, Torhaus. Umbrella site openbrod.org.
pitch:
  - "**[openbrod.org](https://openbrod.org)** — four developer tools, plus the rest of the open-source work, with documentation and releases."
  - "**7-Zip-JBinding** — Java access to the 7-Zip algorithms; in production worldwide since 2007."
  - "**Stunt, langium-tools, MIG-Ace** — JUnit 5 mocking, a Langium toolkit, and schema migrations you can prove."
  - "**Torhaus, Redmine, xtextcasts.org** — agent hosting, plugins, and teaching."
---
## openbrod.org

All my open-source work is collected at **[openbrod.org](https://openbrod.org)** — project pages, documentation, release notes and the roadmap for each. GitHub is at [github.com/borisbrodski](https://github.com/borisbrodski).

## The projects

**7-Zip-JBinding** is the long-runner: a Java binding for the 7-Zip compression algorithms, founded in November 2007 and maintained ever since, with native builds for Windows, Linux and macOS in 32 and 64 bit plus ARM. About 450,000 downloads on Maven Central in a recent three-month window (late 2026).

**Stunt** mocks the code you cannot inject into. It is a JUnit 5 framework that rewrites classes in place — statics, private methods, final classes, objects created with `new`, and JDK types — so production code does not have to be redesigned for testability. Java 17+, Apache-2.0, with a guide for moving off JMockit. Site: [stuntmock.openbrod.org](https://stuntmock.openbrod.org/).

**langium-tools** is the work around a Langium grammar, already built: one list of lexer, parser and validation issues, generators that rewrite a file only when its content changed, and snapshot tests for whole trees of generated files. TypeScript, Langium 4.4, MIT, on npm. Site: [langium-tools.openbrod.org](https://langium-tools.openbrod.org/).

**MIG-Ace** is a migration framework for PostgreSQL and Hibernate. It migrates a database that already holds real data and proves the result matches the schema the application expects. Kotlin and Gradle, Apache-2.0, in development. Site: [migace.openbrod.org](https://migace.openbrod.org/).

**Torhaus** is the secure host: a framework that runs any AI agent harness in kernel-enforced compartments with default-deny egress, a credential broker and a tamper-evident audit log — built on the assumption that the model itself may be hostile. Apache-2.0, early development.

**Redmine plugins** — workflow integration with Git and Gerrit, data-exchange plugins, and the audits of other people's plugins that come with running Redmine in production.

**xtextcasts.org** — screencasts on Xtext and language engineering.

## How I work in the open

Reproducible builds, a test suite on every supported platform, release notes that say what changed, and issues answered. Contributions welcome on all of them.
