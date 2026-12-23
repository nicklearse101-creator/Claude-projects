---
name: unreal-game-project
description: "Nik's Unreal survival game (project 'Unreal', started 23 Dec 2026): install state, project folders, Nova import status, next step"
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

**23 Dec 2026, evening:** Nik said yes to removing Delta Force; uninstalled through Steam, D: now has 186 GB free. UE-LocalDataCachePath (user variable) = D:\UnrealCache is set. The game is Dead Road (driving + scavenging survival, starts from the vehicle template) and Nik wants the Nova as the car. 21:04: Nik started the 5.9 download (about 30 GB), it goes to D:\UE_5.9. NEXT = when Nik says it is finished, check the install has Templates & Feature Packs + Engine Source, and check the cache really lands on D:.

**23 Dec 2026, 22:55:** Install checked OK: 5.9.0 in D:\UE_5.9 (31 GB, templates + engine source), cache in D:\UnrealCache, only about 0.2 GB of Unreal files on C:.
Nik made the project D:\Claude\DeadRoad from the Vehicle template (Blueprint only, start map Lvl_VehicleBasic, car input + SportsCar/OffroadCar included). The open editor runs Unreal's own MCP server on port 8000 at /mcp.
Codex (Nik's choice) rigged a COPY of the Nova: D:\Claude\DeadRoad_Nova (nova_rigged.blend, export\SK_Nova.fbx + door/wiper/wheel animations, report Nova.html). 13 bones, 1 mesh, 2,769,311 triangles, 100 material slots, full detail on purpose for now. Codex was importing it to /Game/Vehicles/NovaGTE through test copies in D:\ClaudeData\tmp\nova_rig; do not touch DeadRoad or the Nova files until Nik says Codex is done.
NEXT = after that: check it drives and the frame rate, then make a lighter in-game version (fewer triangles and material slots), then the plain road.

**23 Dec 2026, 23:07:** Codex finished: 129 files in D:\Claude\DeadRoad\Content\Vehicles\NovaGTE (SK_Nova, skeleton, physics asset, 100 materials, 4 clips). Read D:\Claude\DeadRoad_Nova\Nova_Unreal_Handover.md first. Not driveable yet, and shading, glass and collision are unchecked on screen. NEXT = once Nik has looked and closed Unreal: build the Nova vehicle pawn (front wheel drive, wheel radius 29.15 cm, front calipers steer but do not roll), then frame rate / lighter version, then the plain road.