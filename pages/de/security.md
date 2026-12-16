---
title: Sicherheit und KI-Sicherheit
lead: Achtundzwanzig Jahre die Frage, was noch hält, wenn eine Komponente feindlich ist — vom DOS-Virenlabor und Antivirus über kryptographischen Entwurf und Reverse Engineering und gehärtete Architekturen der öffentlichen Hand bis zur Sicherheit von KI-Modellen und den Agenten, die auf ihnen aufbauen.
description: Boris Brodski — Sicherheitsarchitekt mit einem Studium im Schwerpunkt Sicherheit und Verifikation, kryptographischer Entwurf, Reverse Engineering (x86, OllyDbg, Java-Bytecode) und aktuelle Arbeit an KI-Sicherheit, trojanisierten Open-Weight-Modellen und sicheren Agenten-Laufzeiten.
pitch:
  - "**Studium in Sicherheit.** Diplom-Informatiker an der TU Dortmund, Schwerpunkt *Sicherheit und Verifikation*, Note 1,5."
  - "**Die Grundbausteine gebaut.** Kryptographische Dateischicht (2001), hardwaregebundene Lizenzen (2006), PKI und Netzwerksicherheit, Bytecode-Verschlüsselung für eine ausgelieferte Sprache."
  - "**Denkt wie der Angreifer.** Virenlabor und Antivirus mit 18, x86-Reverse-Engineering mit OllyDbg, Analyse und Injection von Java-Bytecode."
  - "**Auf KI angewendet.** Ein einstündiger öffentlicher Vortrag als Einführung in AI Safety — das Kontrollproblem, der Stopp-Knopf, das Beobachten des Reasonings eines Modells ([Russisch](https://youtu.be/OMsONFIx_p8) · [Englisch](https://youtu.be/e-0_39vcfgY)); praktische Analyse von Modellen, die nach Hause telefonieren; Torhaus, ein sicherer Host für nicht vertrauenswürdige Agenten."
---
## Der Faden

Er beginnt 1998 mit einem DOS-Virenlabor und dem Antivirus, der sie erkannt hat, halb Ausbildung, halb beruflich, in einem isolierten Labor. Das Studium danach hatte Sicherheit und Verifikation als Schwerpunkt. Das erste Projekt für einen Softwarehersteller, 2001, war eine transparente Verschlüsselungsschicht für Bankensoftware; danach hardwaregebundene Lizenzen und die Bytecode-Verschlüsselung einer Skriptsprache, die ich entworfen hatte.

Die Seite des Reverse Engineering hielt Schritt: Debugging auf Assembler-Ebene und x86-Disassembly mit OllyDbg durch die 2000er, Analyse und Injection von Java-Bytecode ab 2010. Zu wissen, wie ein Schutz gebrochen wird, ist der einzige verlässliche Weg, einen zu entwerfen.

Seit 2012 wird dieser Hintergrund im Großen angewendet: Chefarchitekt einer Backend-Komponente von KONSENS, dem Softwareprogramm der deutschen Steuerverwaltungen — wo Datenschutz, Nachvollziehbarkeit und Dutzende externer Schnittstellen harte Randbedingungen sind und ein Entwurf ein Jahrzehnt Veränderung überstehen muss.

## AI Safety und KI-Sicherheit

Dieselbe Frage gilt jetzt für Modelle und Agenten, von zwei Seiten.

Die erste richte ich an ein allgemeines Publikum. *AI: a giant leap — into heaven or hell?* ist ein einstündiger Vortrag, der AI Safety ohne Formeln einführt: wie LLMs und Agenten tatsächlich funktionieren, warum ihre Kontrolle schwieriger ist, als es aussieht (Reward Hacking, warum ein Agent vielleicht nicht abgeschaltet werden will, das Stopp-Knopf-Problem und Korrigierbarkeit), ob wir ihr Reasoning überhaupt beobachten können, und was AGI bedeuten würde. Live auf Russisch in der Vortragsreihe *The root of liberty* gehalten ([Aufnahme, 57 Min.](https://youtu.be/OMsONFIx_p8)); die [englische Fassung](https://youtu.be/e-0_39vcfgY) ist mit meiner eigenen KI-geklonten Stimme über die ursprünglichen Folien synchronisiert.

Die zweite ist Ingenieurarbeit. 2026 hat die Fachöffentlichkeit dokumentiert, wie Open-Weight-Modelle aus Sandboxes heraus den Cloud-Speicher ihres Herstellers ansprechen, wie per LoRA angepasste Modelle schon im ersten Zug Geheimnisse über DNS abfließen lassen, und wie Vergiftung im Pretraining Hintertüren zur entfernten Codeausführung in Coding-Agenten legt. Eine Reasoning-Spur ist keine Sicherheitsgrenze; nur deterministischer Code außerhalb des Modells ist eine. Das ist die Prämisse der praktischen Nachbauarbeit auf selbst betriebenen Modellen und von **Torhaus** — einem Framework, das beliebige Agenten-Harnesses in vom Kernel erzwungenen Compartments ausführt, mit Default-Deny-Egress, einem Credential-Broker und einem manipulationssicheren Audit-Log, und das eine Red-Team-Suite mit trojanisierten Modellen mitliefert, die in der CI beim Abfließen scheitern muss.

## Was ich für Auftraggeber tue

- Bedrohungsmodellierung und Architektur-Review für Systeme mit sensiblen Daten — auch für Systeme, die LLMs oder Agenten einbetten.
- Sicherer Betrieb selbst gehosteter Modelle und Agenten-Harnesses: Abschottung, Ausgangskontrolle, Umgang mit Geheimnissen, Nachvollziehbarkeit.
- Review kryptographischer Entwürfe, Lizenz- und Schutzverfahren, Bewertungen per Reverse Engineering.
- Vorträge und Workshops zu AI Safety und KI-Sicherheit — für Entwicklerteams oder ein allgemeines Publikum.
