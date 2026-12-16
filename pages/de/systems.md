---
title: Systeme und C/C++
lead: Von einem Hobby-Betriebssystem mit 19 bis zu einer JNI-Bibliothek, die für sechs Plattform-/Architekturkombinationen gebaut wird und weltweit im Einsatz ist — C und C++ dort, wo es korrekt, portabel und schnell sein muss.
description: Boris Brodski — Systementwickler; C/C++ seit 1999, JNI (7-Zip-JBinding), plattformübergreifende CMake-Builds, Python–C++-Brücken, Interpreter und Bytecode-VMs, ein eigenes i386-Betriebssystem.
pitch:
  - "**Vom Kernel zur Bibliothek.** Eigenes Betriebssystem in Assembler und Watcom C, i386-Protected-Mode (1999) — Multitasking, Maus- und FAT-Treiber, Systembibliotheken. 7-Zip-JBinding, eine JNI-Bibliothek in Produktion seit 2007."
  - "**Portabel von Anfang an.** Linux, macOS, Windows, 32/64 Bit, ARM — CMake, CTest, GCC, MinGW, eine Testsuite überall."
  - "**Sprachlaufzeiten.** Interpreter und Bytecode-VM für IDScript; Brücken von C zu Skript und von Python zu C++."
  - "**Modernes C++.** Template-Metaprogrammierung, wo sie Sicherheit bringt, einfaches C, wo es Klarheit bringt."
---
## 7-Zip-JBinding

Das Aushängeschild: eine JNI-konforme C++-Bibliothek um die 7-Zip-Algorithmen mit einer archivformatunabhängigen Java-API, passwortgeschützte und mehrteilige Archive, gebaut für Windows, Linux und macOS in 32 und 64 Bit plus ARM, mit einer Testsuite, die auf jedem Ziel läuft. 2007 gegründet, seither gepflegt, etwa 450.000 Downloads auf Maven Central in einem jüngeren Dreimonatsfenster (Ende 2026). Innen viel C++-Metaprogrammierung; außen eine einfache API.

## Brücken und Portierungen

Eine Python-↔-C++-Brücke für einen CAD-Hersteller über mehrere Interpreter-Versionen und Architekturen; eine Qt-Anwendung von Windows nach Linux gebracht, mit einem neuen CMake-Build; die C-↔-Skript-Brücke und die Bytecode-VM von IDScript; eine stdio-ähnliche Verschlüsselungsschicht in C.

## Wo es angefangen hat

1999, mit einem Freund, halb und halb: ein eigenes Betriebssystem in Assembler und Watcom C für den i386-Protected-Mode. Multitasking, ein Maustreiber, ein FAT-Treiber und die Systembibliotheken, auf Speicherverwaltung, Boot und einem Scheduler. Es war ein Hobbyprojekt, kein Teil einer Ausbildung. Der größte Teil der Zeit ging in das Selbststudium des Betriebssystem-Entwurfs.

## Was ich für Auftraggeber tue

- Native Bibliotheken und Bindungen: JNI, Python-Erweiterungen, C-APIs.
- Plattformübergreifende Build-Systeme und CI für C/C++.
- Portierung, Performance-Arbeit, und gelegentlich die Rettung eines Builds, den niemand mehr versteht.
