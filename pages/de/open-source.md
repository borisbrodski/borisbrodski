---
title: Open Source
lead: Die gesamte Open-Source-Arbeit liegt unter einem Dach auf openbrod.org — 7-Zip-JBinding seit 2007, Stunt, langium-tools, MIG-Ace, Redmine-Plugins, die Screencasts auf xtextcasts.org und Torhaus.
description: Boris Brodski — Open-Source-Maintainer; 7-Zip-JBinding, Stunt, langium-tools, MIG-Ace, Redmine-Plugins, xtextcasts.org, Torhaus. Dachseite openbrod.org.
pitch:
  - "**[openbrod.org](https://openbrod.org)** — vier Entwicklerwerkzeuge, plus die übrige Open-Source-Arbeit, mit Dokumentation und Releases."
  - "**7-Zip-JBinding** — Java-Zugriff auf die 7-Zip-Algorithmen; weltweit in Produktion seit 2007."
  - "**Stunt, langium-tools, MIG-Ace** — JUnit-5-Mocking, ein Langium-Werkzeugkasten, und Schema-Migrationen, die sich beweisen lassen."
  - "**Torhaus, Redmine, xtextcasts.org** — Agenten-Hosting, Plugins und Vermittlung."
---
## openbrod.org

Meine Open-Source-Arbeit ist auf **[openbrod.org](https://openbrod.org)** gesammelt — Projektseiten, Dokumentation, Release Notes und die Roadmap zu jedem. GitHub liegt unter [github.com/borisbrodski](https://github.com/borisbrodski).

## Die Projekte

**7-Zip-JBinding** ist der Langläufer: eine Java-Bindung an die 7-Zip-Kompressionsalgorithmen, im November 2007 gegründet und seither gepflegt, mit nativen Builds für Windows, Linux und macOS in 32 und 64 Bit plus ARM. Etwa 450.000 Downloads auf Maven Central in einem jüngeren Dreimonatsfenster (Ende 2026).

**Stunt** mockt den Code, in den man nichts injizieren kann. Es ist ein JUnit-5-Framework, das Klassen an Ort und Stelle umschreibt — Statisches, private Methoden, finale Klassen, mit `new` erzeugte Objekte und JDK-Typen — sodass Produktionscode nicht erst testbar umgebaut werden muss. Java 17+, Apache-2.0, mit einem Leitfaden für den Wechsel weg von JMockit. Seite: [stuntmock.openbrod.org](https://stuntmock.openbrod.org/).

**langium-tools** ist die Arbeit rund um eine Langium-Grammatik, schon gebaut: eine Liste von Lexer-, Parser- und Validierungsproblemen, Generatoren, die eine Datei nur umschreiben, wenn sich der Inhalt geändert hat, und Snapshot-Tests für ganze Bäume erzeugter Dateien. TypeScript, Langium 4.4, MIT, auf npm. Seite: [langium-tools.openbrod.org](https://langium-tools.openbrod.org/).

**MIG-Ace** ist ein Migrationsframework für PostgreSQL und Hibernate. Es migriert eine Datenbank, die bereits echte Daten enthält, und weist nach, dass das Ergebnis zum Schema passt, das die Anwendung erwartet. Kotlin und Gradle, Apache-2.0, in Entwicklung. Seite: [migace.openbrod.org](https://migace.openbrod.org/).

**Torhaus** ist der sichere Host: ein Framework, das beliebige KI-Agenten-Harnesses in vom Kernel erzwungenen Compartments ausführt, mit Default-Deny-Egress, einem Credential-Broker und einem manipulationssicheren Audit-Log — gebaut unter der Annahme, dass das Modell selbst feindlich sein kann. Apache-2.0, frühe Entwicklung.

**Redmine-Plugins** — Workflow-Integration mit Git und Gerrit, Plugins für den Datenaustausch, und die Audits fremder Plugins, die zum Betrieb von Redmine in Produktion gehören.

**xtextcasts.org** — Screencasts zu Xtext und Language Engineering.

## Wie ich offen arbeite

Reproduzierbare Builds, eine Testsuite auf jeder unterstützten Plattform, Release Notes, die sagen, was sich geändert hat, und beantwortete Issues. Beiträge sind auf allen willkommen.
