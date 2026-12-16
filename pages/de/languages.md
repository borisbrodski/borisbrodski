---
title: Programmiersprachen und DSLs
lead: Eine vollständige Sprache vom Parser bis zur IDE, zwei Jahrzehnte Xtext, und domänenspezifische Sprachen, die zum primären Spezifikationsartefakt einer bundesweiten Steuerplattform wurden. Screencasts dazu auf xtextcasts.org.
description: Boris Brodski — Language Engineer; Entwurf von IDScript (Parser, Bytecode-VM, IDE), Xtext- und Langium-Arbeit seit 2006, modellgetriebene Entwicklung, Autor von xtextcasts.org.
pitch:
  - "**Eine Sprache gebaut.** IDScript: Syntax, Hochleistungsparser, Bytecode-Compiler und VM, Standardbibliothek, C-Brücke, OLE-Automation, Eclipse-RCP-IDE — vier Jahre, im Produktiveinsatz."
  - "**Xtext seit 1.0, jetzt Langium.** DSLs seit über einem Jahrzehnt im Kern einer Plattform der öffentlichen Hand; Vorträge auf der XtextCON und der EclipseCon; [xtextcasts.org](https://xtextcasts.org)."
  - "**Modellgetrieben, ernsthaft.** Geschichtete DSLs, die Persistenz, Dienste und UI erzeugen — entworfen, gebaut und gepflegt, keine Folienware."
  - "**Parser-Werkzeugkasten.** JavaCC, Yacc/Bison, ANTLR, von Hand geschrieben; Haskell für die Ideen."
---
## IDScript

Zwischen 2002 und 2007 habe ich eine neue Version einer firmeneigenen Skriptsprache für kundenspezifische Prozesse entworfen und implementiert: Regelwerke, Workflows, Dokumentenerzeugung, Auswertung von PDF-Formularen. Alles, was eine Sprache braucht — Syntax, ein Hochleistungsparser, Bytecode-Compiler, virtuelle Maschine, Standardbibliothek, eine bidirektionale C-↔-Skript-Brücke, generische OLE-Automation von Word und Excel, eine Plugin-Schnittstelle, Bytecode-Verschlüsselung, ein Konverter von der alten Syntax, eine Eclipse-RCP-IDE und ein LaTeX-Handbuch. Ausgeliefert an Banken und Immobilienunternehmen.

## Xtext und modellgetriebene Entwicklung

Xtext kam 2006 mit Version 1.0, zuerst in einem modellgetriebenen RAD-Framework, das Persistenz, Server- und Client-Schicht aus zwei geschichteten DSLs erzeugte, dann in einem zehnseitigen Webformular aus einer DSL. Seit 2012 steht es im Herzen der KONSENS-Backend-Komponente, die ich architektonisch verantworte: Textmodelle als primäres Artefakt, über ein Jahrzehnt von einem Team von 25+ gepflegt und weiterentwickelt. Diese Geschichte war der XtextCON-Vortrag 2014 „Pay your taxes with Xtext“. Neuere Arbeit nutzt Langium.

## Vermittlung

Auf xtextcasts.org liegen die Screencasts; die Vorträge auf Eclipse DemoCamps und der EclipseCon behandelten eingebettete DSLs zum Testen von Enterprise-Anwendungen, daraus wurde auch ein Artikel im Eclipse Magazin.

## Was ich für Auftraggeber tue

- Entwurf von Sprachen und DSLs: Syntax, Semantik, Werkzeuge, Migration aus Altformaten.
- Xtext- und Langium-Projekte — neue, oder die Rettung solcher, die ohne Plan gewachsen sind.
- Modellgetriebene Architekturen, die Code erzeugen, den man pflegen kann.
- Schulung und Coaching für Teams, die DSLs einführen.
