---
title: Systems & C/C++
lead: From a hobby operating system written at 19 to a JNI library compiled for six platform/architecture combinations and used worldwide — C and C++ where it has to be correct, portable and fast.
description: Boris Brodski — systems programmer; C/C++ since 1999, JNI (7-Zip-JBinding), cross-platform CMake builds, Python–C++ bridges, interpreters and bytecode VMs, an own i386 operating system.
pitch:
  - "**Kernel to library.** Own operating system in assembler and Watcom C, i386 protected mode (1999) — multitasking, mouse and FAT drivers, system libraries. 7-Zip-JBinding, a JNI library in production since 2007."
  - "**Portable by construction.** Linux, macOS, Windows, 32/64 bit, ARM — CMake, CTest, GCC, MinGW, one test suite everywhere."
  - "**Language runtimes.** Interpreter and bytecode VM for IDScript; C ↔ script and Python ↔ C++ bridges."
  - "**Modern C++.** Template metaprogramming where it buys safety, plain C where it buys clarity."
---
## 7-Zip-JBinding

The flagship: a JNI-conformant C++ library around the 7-Zip algorithms with an archive-format-independent Java API, password-protected and multi-part archives, built for Windows, Linux and macOS in 32 and 64 bit plus ARM, with a test suite that runs on every target. Founded in 2007, maintained since, about 450,000 downloads on Maven Central in a recent three-month window (late 2026). Heavy C++ metaprogramming inside; a simple API outside.

## Bridges and ports

A Python ↔ C++ bridge for a CAD manufacturer across several interpreter versions and architectures; a Qt application moved from Windows to Linux with a new CMake build; the C ↔ script bridge and bytecode VM of IDScript; a stdio-like encryption layer in C.

## Where it started

In 1999, with a friend, half and half: an own operating system in assembler and Watcom C for the i386 protected mode. Multitasking, a mouse driver, a FAT driver and the system libraries, on top of memory management, boot and a scheduler. It was a hobby project, not part of any course. Most of the time went into teaching myself operating-system design.

## What I do for clients

- Native libraries and bindings: JNI, Python extensions, C APIs.
- Cross-platform build systems and CI for C/C++.
- Porting, performance work, and the occasional rescue of a build nobody understands any more.
