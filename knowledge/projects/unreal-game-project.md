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

**24 Dec 2026, 00:30: THE NOVA DRIVES.** Project = git repo D:\Claude\DeadRoad (main, committed; GitHub push waits for an empty private repo `dead-road`, the connector cannot create repos). Read README.md and Tools/NOTES.md first. Opens on Content/DeadRoad/Maps/L_FirstDrive (3 km plain A-road), car = Content/DeadRoad/Nova/BP_Nova. Keys: WASD, Space, Tab camera, L lights, O doors, P wipers, Backspace reset.
Lighter Nova: 2.77M -> 0.80M triangles, 100 -> 5 materials, 3 distance versions; full-detail SK_Nova kept in Content/Vehicles/NovaGTE (474 MB, not in git). Measured on Nik's PC in the hidden editor: 1080p 49 -> 63 fps, native 4K 25 -> 26 fps (the sky/lighting is the 4K cost, not the car).
Backup before this work: D:\Claude\DeadRoad_BACKUP_2026-12-23_before_driveable.
**Lessons:** Unreal 5.9 bans MSVC 14.51 (the one installed), so Blueprint only unless 14.50 is installed on C:. Blueprints can be written as text through the editor's own MCP server (Graph DSL tools). Scripted Unreal starts must set UE-LocalDataCachePath themselves or the cache lands on C:.
NEXT = Nik drives it and gives feedback; then push to GitHub, then the next step of the game plan.

**24 Dec 2026, 01:35:** Nik asked (from bed) for engine sound, dash needles, lights incl. interior, and a better sky. All done and committed: keys L lights, H main beam, Q/E/Z indicators, I interior light, N time of day. Engine sound is synthesised (Tools/make_engine_sound.py) and I cannot hear it, so Nik must judge it. Real 4K window: 59 -> 77 fps by day, about 57 at night in the test window (the earlier "25 fps at 4K" was native rendering, not what Nik gets).
Building the car mesh with the graphics card reset the display driver twice: use -nullrhi (Tools/NOTES.md).
NEXT = Nik's morning test drive; GitHub push still waits for the empty private `dead-road` repo.

**How Nik wants updates (24 Dec 2026):** "Let me know what you're doing as you go": post a short message in the thread as each part of a job is finished, not only the checklist and one report at the end.

**24 Dec 2026, about 01:45:** bonnet (key B) and boot (key V) open in the game, asked for by Nik as "important". Hinges come from the Nova v4 project's rig.py. In-game car is 0.84M triangles, still about 76 fps. Committed. NEXT unchanged: Nik's test drive, his pick for the sky, the empty private `dead-road` repo.

**Engine sound (24 Dec 2026, Nik's decision, not a suggestion):** use an Assetto Corsa one, not Freesound. Nik then asked for a small 1.6 petrol hatchback: NIK PICKED THE SAXO (24 Dec): citroen_saxo_cup is in the game; its bank is Scribsound's Escort RS1600. Made by Tools/ac_engine_sound.py + ue_private_sound.py; the loops sit in SoundPrivate folders that git ignores (Kunos's property, never upload or release). Previews in (D:/Claude/DeadRoad_Nova_light/sound_previews); swapping car = two scripts, see Tools/NOTES.md. NEXT = Nik drives it.

**24 Dec 2026, 11:45:** weather done from Nik's six Grok pictures (key M: fair, grey rain, foggy morning, stormy sunset, clear night); numbers in Tools/sky_graph.py. Wheels looked smeared when driving = Unreal motion blur, now off. Cloud threads are making damage, scavenging/fuel, map, roadside models, signs (Blueprint only, because MSVC 14.51 is banned; adding 14.50 goes on C: and needs Nik's yes). NEXT = Nik's drive, then import the cloud threads' files; missing: rain on the windscreen, cracked road, long grass, wrecks.
Later 24 Dec: weather is now dynamic (Nik: "Weather would be dynamic so use as reference"): 1-hour day, spells of 4 to 9 min, blends by itself. Nik drove it: weather looks cool, car works well. Nik wants photorealistic graphics from free Unreal/Fab assets only; Fab cache must be moved to D:\UnrealCache\FabLibrary first (default is on C:).

**24 Dec 2026, 14:30: FIRST STRETCH PLAYABLE, separate copy.** Nik plays `D:\Claude\DeadRoad_Play\Play Dead Road.bat` (map stretch 1, survival, damage, story, 27 free Fab packs). Its Content is hard links to the working copy `D:\ClaudeData\tmp\deadroad\proj`: never edit files there in place. Nik's own project D:\Claude\DeadRoad does NOT have the new Content yet (tools and config committed, 5b200ff). Packs being used: `D:\ClaudeData\tmp\deadroad\in`, Nova graphs with damage hooks in `...\ng`.
Tested: petrol run, title, intro videos, driving 335 to 1010 m. NOT tested: crash, repair, saving, dying, driving at 4K (title screen 41 fps at 4K).
**Lesson:** a blueprint write can say ok and still fail to compile; search the log for "failed to compile".
NEXT = Nik's feedback; put the title-clock fix (already in the story pack's text) into the blueprint; 4K driving check; crash and repair test; world sounds pack; then move it all into D:\Claude\DeadRoad (gitignore the Fab and tree packs). Keep my Unreal closed while Nik plays.

**24 Dec 2026, 16:20:** second playable version in D:\Claude\DeadRoad_Play (trees fixed, Tab inventory, U repairs, rewritten words, world sounds; saving and no-respawn tested). Sources committed locally in D:\Claude\DeadRoad SourceArt/{survival,story,damage,sounds}; Content still only in the test copy.
Nik's decisions: on-screen words short and plain ("the hints are a bit ai"), longer hints OK in the tutorial; searched places never refill in a journey; finish the whole first map (tent to farmhouse) before forks in the road; then a packaged Windows version for friends (cards as good as Nik's), keeping the Assetto engine sound.
Repo github.com/nicklearse101-creator/DeadRoad is for notes and issues ONLY: never push the project, assets or SoundPrivate there; sign comments "From: Claude".
NEXT = Nik's feedback on version 2; real models for blocks and white boxes (model packs in the shared folder dead_road/for_pc); dress 900 m to 8.1 km; 4K driving fps; move Content into the real project.

**24 Dec 2026, 20:30: VERSION 3 posted.** `D:\Claude\DeadRoad_Play` = whole first map (8.5 km), arms with corrected fingers, torch, hour-long day. Title 33 fps at 4K. Local commit e2d0377 (never pushed). Save/Continue and crash tests repeated after it: pass.
After it, in the test copy (`D:\ClaudeData\tmp\deadroad\proj`, scripts beside it): Nova looks pack (dirt, rust, dents; backup of the car in `old\nova_before_looks`), then bump starting (`in\bump`), loading pictures (loading1-3 random, loading4 kept for Scotland), garage posters, move into the real project, friends' packaged version.
Story decisions: the Nova was given to the player, who doesn't know that; the cabin is at Ullapool; the car stays steel blue.
Lesson: after `ue_landscape.py` always run `ue_map_look.py` then `ue_sharp_ground.py`; run `epic.sh` after closing the test editor (it shares Nik's editor quality settings).

**25 Dec 2026, 04:45: VERSION 4 posted** (1440p, about 58 fps on the title; dynamic sharpness). In it: garage v3, gearbox, tent and car sleeping, bump start, Nova dirt and dents, new weathers, grassier fields. Local commit "Version 4".
Nik's wishes: AAA look and smooth play; 1440p not 4K; look only a few months empty (hotel, barn, rail bridge, farmhouse stay derelict); real mpg; don't use the professional-3d-modelling skill; approved ambientCG scans and the free Fab European Ash pack (test on one stretch in a separate copy).
Next: tent to garage at top quality: v3 cars, search and roadside props (for_pc zips), signs_light packs, unused Fab scans (mossy walls, fallen leaves, ivy, wheat grass, fence posts), garages_v4 has a separate door and teal bands Nik has not approved. File transfers from the shared folder can take 3.5 min per 11 MB.

**25 Dec 2026, 19:05: VERSION 5 posted.** Ash trees, thick grass to 1.25 km, hawthorn hedges, Dunnock's Garage at 7,380 m, softened verges, solid road, Nanite Nova. Local commit 6c69ef3. Nik: a steady 60 fps is the target, 58 to 59 on the title is tolerable, extra detail only if 60 holds.
Map source is now `in\map5` (map3 + softened verges); full rebuild = `v6.sh`, then `ue_road_solid.py`, `ue_dull_leaves.py`, `ue_nova_nanite.py`.
Open: search Dunnock's by hand and its door, old save test, tree ivy (needs trunk widths), clutch and mpg tests, cottage swaps (houses v3), poster materials, loading pictures, move into the real project, friends' version (the ash trees need r.Nanite.Foliage and an editor-only plugin's material: copy it into /Game first).

**25 Dec 2026, 23:15: VERSION 6 posted** (whole-road grass and ash, F doors in `SourceArt/Doors`, teal Tolley's, all signs_light packs, second hedge pack). Local commit af49da0. Version 5 kept in `D:\ClaudeData\tmp\deadroad\play_v5`; red Tolley's in `old\SM_PetrolStation_red_v3.uasset`. The teal was the coordinator's call, not Nik's.
Rule learnt: run `nik.sh` before EVERY Unreal job, not once per batch; on 25 Dec my jobs overlapped Nik's session 20:30 to 20:44.
Test traps: the test driver dies of thirst after about 8 minutes (Phase 5), which looks like a car fault; settings like the gearbox can only be changed through the menu (`gearset.py`).
Next: houses v3 + `placements_cottages.csv`, then village, derelict (hotel, church, bridges, farmhouse); driving speed after the planting is not measured.

**26 Dec 2026, 05:25: VERSION 7 in DeadRoad_Play and posted** (new village, hotel, farmhouse, barn, well, rail bridge; furniture at search spots; name signs; brighter dim rooms; no bare mud). Version 6 kept in `D:\ClaudeData\tmp\deadroad\play_v6`. Driving 13.8 ms country, 12.7 ms village (graphics time); title 59 to 60 fps.
Next: loading pictures, tree ivy, church / stone bridge popping check, petrol use on hills (21 to 23 mpg measured at 31 to 36 mph over short runs), Grok's buildings when fixed, move into the real project, friends' version.

**26 Dec 2026, 08:30:** ivy on trunks, loading slideshow (startup movie), petrol checked (36 mpg at a steady 38 mph). The whole game is now in the REAL project `D:\Claude\DeadRoad` (committed, never pushed; Fab packs are ignored by git; files are hard links to the test copy, KV_Foliage and Scene_RoadsideConstruction left out as unused). Old config in `D:\ClaudeData\tmp\deadroad\old\real_before_move`. Next: friends' version (package, no Unreal needed).

**26 Dec 2026, 14:00:** friends' version: `friends` copy cooked with 0 errors, test keys out. Unreal bans MSVC 14.51 (memory corruption), so 14.50 is needed; Nik OK'd it on D:. Layout downloaded to `D:\ClaudeData\vsbt\layout`; first install ended 1602, rerun `inst.ps1` when Nik can click Yes, then `pack.sh Development`. Full handover: `D:\Claude\DeadRoad\HANDOVER_PC.md`; helper scripts copied to `Tools\pc`. Nik, 26 Dec: weekly usage running out, Grok and GPT may carry on.

**28 Dec 2026:** Nik says the compiler is installed and there is already a share copy of the game (not made by me, unchecked). GPT and Grok have since changed `D:\Claude\DeadRoad_Play` directly: NEVER copy the main project or test copy over it without first comparing, or their work is lost. Nik reports blurry driving is back (looked into in another project thread). Still open from 26 Dec: overexposed rain sky, rucksack needs its own storage with space shown.

**29 Dec 2026, 18:35:** the version with real grass, field gates, furnished homes, new screens, map, shelter and rabbits is in DeadRoad_Play since 18:30; live state, traps and next steps are in `D:\ClaudeData\tmp\deadroad\STATE.md` (read it first). Nik wants graphics at full quality whatever the fps. Weather look: the darker midday rain (Nik, 28 Dec). Old saves do not matter to Nik. The remember plugin was turned off on 29 Dec (it very likely caused 10 minute freezes); leave it off.

**29 Dec 2026, 15:20:** old snapshots deleted with Nik's yes (play_v5 to v13, play_before*, master_pre*, old ckpt_* except ckpt_allpacks, inn_test, Shots28, P1_79,
friends_26dec, Codex Lab and Merge, DeadRoad_BACKUP_2026-12-23). Restore points left: `play_v14`, `old\ckpt_allpacks`, git. See [[pc-drive-space]].

**29 Dec 2026 22:00:** stopped for the usage limit. Playable game = test copy (Equip, louder voices, no grass shadows, brakes 1150/650, fog/rain light, running drops). Next: OneArms, FireFuel, Coat packs. Read `D:/Claude/Handoff/WHERE_CLAUDE_STOPPED.md` first, including what GPT/Grok/Nik added at the bottom since.
