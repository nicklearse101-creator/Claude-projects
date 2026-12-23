---
name: unreal-game-project
description: "Nik's Unreal survival game (project 'Unreal', started 23 Dec 2026): PC check results, what is installed, disk space problem, install plan"
metadata:
  node_type: memory
  type: project
  originSessionId: 58f5ae5e-a47c-48c5-bd24-70d9ce9ab1ce
  modified: 2026-12-23T20:55:25.516Z
---

Nik wants to build a survival game in Unreal, starting from nothing (23 Dec 2026). The concept is worked out in a separate
thread from the PC setup.

**PC checked 23 Dec 2026:** Ryzen 5 PRO 4650G (6 cores), 64 GB RAM, RX 6700 XT, Windows 11 23H2. Meets Epic's 5.9 recommended
specs; the CPU is below Epic's 12-16 core advice for compiling C++, so big compiles are slow.
**Already there:** Epic Games Launcher (C:, games go to D:\epic), Git + LFS, VS Build Tools 2026 with MSVC 14.51.
Unreal itself was NOT installed.
**Problem:** disk space. Free that day: C: 5.8 GB, D: 70 GB, F: 53 GB, E: 41 GB.

**Plan (Nik's yes needed before installing):** Unreal 5.9 (released 10 Dec 2026) on D:, cache moved off C: with the
user variable `UE-LocalDataCachePath` set to a D: folder BEFORE the first launch (the default is C:\ProgramData\Epic\Zen\Data).
Nik signs in to Epic and accepts the licence personally.

**How to apply:** never put engine, cache or projects on C: - see [[feedback-no-c-drive-scratch]] and [[pc-drive-space]].
