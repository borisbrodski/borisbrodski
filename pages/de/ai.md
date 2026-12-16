---
title: KI und maschinelles Lernen
lead: Modelle von null bis zum Produkt — eigene Datensätze, eigenes Training, eigene Inferenz, ausgeliefert als Anwendung, die der Kunde wirklich benutzt. Seit 2025 auch Open-Weight-LLMs auf eigener Hardware, LoRA-Feintuning und die Agent-Harnesses darum herum.
description: Boris Brodski — Ingenieur und Architekt für maschinelles Lernen; Vision-Modelle von der Datenerhebung bis zur Kundenanwendung, eigene Handelsmodelle, LoRA-Feintuning und lokale Agent-Harnesses auf eigener Hardware.
pitch:
  - "**Von null bis zum Produkt, allein.** Maskendetektor: Datensatz erhoben und beschriftet, Modell in TensorFlow entworfen und trainiert, Echtzeit-Inferenz mit OpenCV, Gtk-Anwendung und Web-Monitoring an den Kunden ausgeliefert."
  - "**Eigene Modelle, nicht nur Feintuning.** Handelsmodelle auf Marktdaten mit sauberer Walk-forward-Auswertung; CUDA, Numba, Colab."
  - "**Lokale LLMs durchgängig.** Selbst betriebene Inferenz, LoRA-Feintuning, Agent-Harnesses, Skills und MCP-Werkzeuge, Orchestrierung mehrerer Agenten."
  - "**Mathematisches Fundament.** Deep Learning Specialization, Reinforcement Learning, MIT-Statistik — und ein Physik-Nebenfach."
---
## Vision-Modelle von der Datenerhebung bis zur Kundenanwendung

Der COVID-Maskendetektor ist das Projekt, das ich zuerst nenne, weil die ganze Schleife in einer Hand liegt. Es gab keinen Datensatz, also habe ich einen erhoben und beschriftet. Das Modell wurde von Grund auf in TensorFlow entworfen und trainiert und musste in Echtzeit auf gewöhnlicher Hardware laufen, also ging die Inferenz über OpenCV. Der Kunde musste es konfigurieren und beobachten können, also wurde es mit einer Gtk-Konfigurationsanwendung und Web-Monitoring ausgeliefert. Vom ersten Foto bis zum eingesetzten Produkt in wenigen Monaten, als Ein-Personen-Projekt.

## Eigene Modelle für schwache Signale

Die Handelsarbeit war die andere Art von Problem: Daten im Überfluss, Signal knapp. Feature-Pipelines in PostgreSQL, TensorFlow-Training auf CUDA und Colab, und die Auswertungsdisziplin — Walk-forward-Tests, Prüfung auf Leakage — die entscheidet, ob ein Modell echt ist.

## Lokale LLMs, LoRA und Agenten

Seit 2025 liegt der Schwerpunkt auf offenen Sprachmodellen auf eigener GPU-Hardware: Betrieb mit llama.cpp und vLLM, LoRA-Feintuning für Fachaufgaben, und die Agent-Harnesses darüber — Skills schreiben, Werkzeuge und MCP-Server anbinden, mehrere Agenten über Matrix orchestrieren. Die Sicherheit dieses Stacks ist ein eigenes Thema; siehe [Sicherheit und KI-Sicherheit](/security/). Für eine Einführung für ein allgemeines Publikum, was diese Systeme sind und warum ihre Kontrolle schwer ist, gibt es meinen einstündigen Vortrag *AI: a giant leap — into heaven or hell?* ([Russisch](https://youtu.be/OMsONFIx_p8) · [Englisch](https://youtu.be/e-0_39vcfgY)).

## Was ich für Auftraggeber tue

- Machbarkeit und Datenstrategie: ist genug Signal da, und was würde es kosten, es zu erheben?
- Modellentwurf, Training und Auswertung — mit der ehrlichen Zahl am Ende.
- Produktisierung: Inferenzdienste, Desktop- oder Web-Oberflächen, Monitoring.
- Selbst gehostete LLM-Deployments: Modellwahl, Betrieb, Feintuning, Agenten-Integration — auf Hardware, die Sie kontrollieren.
