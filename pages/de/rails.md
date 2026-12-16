---
title: Ruby on Rails
lead: Ruby seit 2008, Rails seit 2010 — vor allem in Redmine, wo ich große Plugin-Suiten baue, Plugins Dritter prüfe und die Installationen in Produktion betreibe. Puppet für alles darum herum.
description: Boris Brodski — Entwickler für Ruby on Rails und Redmine; große Redmine-Plugin-Suiten, Sicherheitsaudits von Plugins, containerisierter Betrieb mit Backup und Anonymisierung; Puppet.
pitch:
  - "**Redmine-Spezialist.** Plugin-Suiten für den Datenaustausch mit externen Systemen; Git/Gerrit-Workflow; und der Betrieb der Installationen selbst."
  - "**Audits, nicht nur Features.** Sicherheitsreview von Open-Source-Plugins Dritter, bevor sie in Produktion gehen."
  - "**Betrieb inklusive.** Podman-Container, Restic-Backups, Datenanonymisierung für Testsysteme, JMeter-Lasttests."
  - "**Ruby jenseits von Rails.** Puppet-Module und Infrastructure as Code für eine große Java-Plattform."
---
## Redmine

Redmine ist Rails mit fünfzehn Jahren Konventionen obendrauf, und Plugins sind die interessante Stelle. Seit 2022 pflege ich eine große Plugin-Suite für einen Kunden aus dem Energiesektor — bidirektionaler Datenaustausch und Datenpflege mit externen Systemen — und ich betreibe die Installation: containerisiert mit Podman, gesichert mit Restic, lastgetestet mit JMeter, Produktionsdaten anonymisiert, bevor sie eine andere Umgebung erreichen. Jedes Plugin eines Dritten bekommt ein Sicherheitsaudit, bevor es ausgerollt wird.

Die erste Redmine-Arbeit war 2010: ein Plugin, das Feature-driven Development automatisiert hat — ein Branch je Ticket, Überwachung der Branches, aus Commits erzeugte Gerrit-Review-Anfragen — später wiederverwendet, um den Ablauf eines Versicherungsprojekts zu straffen.

## Puppet

Ruby ist auch die Sprache von Puppet, das die Infrastruktur der Java-Plattform beschreibt, die ich architektonisch verantworte. Module schreiben, testen, Umgebungen reproduzierbar halten.

## Was ich für Auftraggeber tue

- Redmine-Plugins: Neuentwicklung, Pflege gewachsener Plugin-Landschaften, Upgrades über Redmine-Versionen hinweg.
- Sicherheitsaudits von Rails-Anwendungen und Plugins.
- Hosting und Betrieb: Container, Backups, anonymisierte Staging-Daten.
- Rails-Anwendungen jenseits von Redmine, und Puppet-Infrastrukturcode.
