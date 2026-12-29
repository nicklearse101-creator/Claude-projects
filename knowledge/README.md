# Knowledge base

Confirmed lessons and project facts from Nik's Claude sessions, kept in sync
automatically from Claude's memory notes (`~/.claude/projects/D--Claude/memory/`)
by `tools/sync-knowledge/sync_memory.sh` at the end of every Claude turn.
Each note is one fact or lesson; **Why** / **How to apply** lines explain it.
Project notes hold dated status — newest entries are at the top of each note.

- `preferences/` — how Nik wants work done (lessons learned the hard way), plus `global-CLAUDE.md`
- `projects/` — Setup Coach, Sunbeam, Escort DTM, Nova GTE, physics watchdog
- `pc-setup/` — PC quirks and tool installs (drive space, AppData redirect, Meshy, Tripo, Blender skills)
- `racing/` — Ratty's Racing championship and race server

Other confirmed write-ups in this repo: `tools/ac-wiper/` (wiper report + proven toolkit),
`docs/Blender_3D_Modelling_Guide.md`, `docs/reports/`.

## Index
- [No shit jobs - any task](preferences/feedback-no-shit-jobs.md) — Nik 26 Nov: a shit job is unacceptable; understand + measure first, fix properly first time, verify closely, never offer to leave a fault (also in global CLAUDE.md)
- [NEVER write to C:, not even temp](preferences/feedback-no-c-drive-scratch.md) — the app's scratchpad is on C:; use D:/ClaudeData/tmp, tell subagents too (Nik furious 2026-11-10); 12 Nov: I may keep his apps updated myself, installs on D: (skin gen = D:\Rattys4SkinGenerator)
- [Name: Nik](preferences/user-name-nik.md) — spell the user's name NIK, never "Nick"
- [Plugins: only when needed, ask first](preferences/feedback-plugins-ask-first.md) — confirm with Nik before using one; list of plugins disabled 23 Dec is in the file
- [Content Manager: use the taskbar button](preferences/feedback-content-manager-taskbar.md) — never open_application("Content Manager") (starts the AC game); click the red CM taskbar icon
- [Setup Coach project](projects/setup-coach-project.md) — install paths, dev-source-of-truth filename/version gotcha, dev tooling location; git repo `D:\Claude\setupcoach-tools` + release routine since v2.5.0; current v3.2.0 (19 Nov: setup-screen window; 16 Nov: v3.0.0 rolled back, relaxed levers, balance target, damper histogram; 3.1.1 panel back + live tyres/what-to-change; locals 191/200); never `sed -i` the CRLF app file
- [Ratty's Racing Dacia Championship](racing/rattys-racing-dacia-championship.md) — user races as Nicklearse101, real-world context for Setup Coach's Dacia work
- [RATBOY's race server](racing/ratboy-race-server.md) — [race server], online Thu/Sun 19:30-22:00, where race-night results live
- [Claude desktop AppData redirect](pc-setup/claude-desktop-appdata-redirect.md) — Store-app redirect breaks junctions in new AppData folders; uv/Bun/MCP_TIMEOUT fixes for plugin servers (2026-09-27)
- [Talbot Sunbeam Lotus AC mod](projects/talbot-sunbeam-lotus-ac-mod.md) — "the Sunbeam": 1981 works rally conversion of the stock Sunbeam mod; physics v7 live 30 Sep (double-wishbone rear, not historical); BACKUP v6 = real four-link axle = Nik's MAIN model, got the 6 Oct model update (floor-anchored belts, splitters, Escort 4-cyl + Lotus badge; install_models.py); README + git repo
- [Escort Mk2 DTM project](projects/escort-mk2-dtm-project.md) — ford_escort_mk2_tuned DTM: v25 model (V8, Mk2 mirrors, treadplate); v26 live 13 Oct = physics rebuilt on the Kunos Escort Mk1 (Sunbeam recipe; model untouched, BACKUP v25 car = the odd v19/DTM hybrid Nik had); repo D:\Claude\escort_mk2_dtm, uncommitted
- [PC drive space](pc-setup/pc-drive-space.md) — C: full, use D: for work/copies; D: cleared 29 Dec 2026 (18 -> 100 GB free), what was kept and the scan scripts are in the file; ~/.claude/plugins/data is a junction to D:\ClaudeData
- [Share across projects](preferences/feedback-share-across-projects.md) — carry findings between watchdog / Sunbeam / Setup Coach; digging pre-authorised ("we want the best from everything")
- [Backup naming](preferences/feedback-backup-naming.md) — backups must say BACKUP and never look newer than the live item; live item carries its version; own mix-ups
- [Video tools on Nik's PC](pc-setup/video-tools-on-nicks-pc.md) — no ffmpeg; WinRT MediaComposition via PowerShell reads/writes MP4, helpers in Downloads\BozzaRacingStudios_intro_source
- [Sunbeam ideas reminder](projects/sunbeam-ideas-reminder.md) — REMIND NIK 2026-09-29: spare wheel, pedals, engine bay, shift light, belts, track width
- [Screenshots: one per finished section](preferences/feedback-screenshots-one-per-section.md) — Nik wants one final image per section, not progress shots (2026-10-06)
- [Blender skills (cc-blender-skill)](pc-setup/blender-skills-cc-blender-skill.md) — 6 skills in ~/.claude/skills (2026-10-12); call mcp__blender__* (not configured); world-reset default clashes with car blends
- [Nova GTE project](projects/nova-gte-project.md) — vauxhall_nova_gte_1989 AC car; 28 Dec 2026: v5.5 LIVE in AC (29 Dec), 8 colours + own plates (exported from nova_v4.blend by tools/nova4/ac, crash damage, wipers, fixed rear axle/torque), notes docs/AC_V5.md; NEXT = Nik's verdict after driving
- [Meshy MCP setup](pc-setup/meshy-mcp-setup.md) — user-scope server, key in settings.json env via Nik's own script, bundled claude.exe path (2026-10-13)
- [Tripo CLI setup](pc-setup/tripo-cli-setup.md) — npm tripo-cli 0.6.1, Nik logs in with `tripo.cmd login`, ask before spending credits (2026-10-13)
- [Deploy: archive installed car first](preferences/feedback-deploy-check-installed.md) — never rmtree an installed car blind; Nik edits in CM between deploys (lost a Nova data change 12 Oct)
- [Use the research tool](preferences/feedback-use-research-tool.md) — Nik 2026-10-19: run the deep-research skill on how a problem is properly solved before tackling it
- [Blender: use plugins + skills](preferences/feedback-blender-use-plugins-skills.md) — Nik 2026-10-19: always load the blender-* skills and use blender-mcp tools for Blender work (standing approval)
- [Judge photo matches by eye](preferences/feedback-judge-by-eye.md) — side-by-side vs photo decides, not projected numbers (matched cameras can be locally wrong); check close-up in Blender before moving on
- [Nova: compare to the pictures](preferences/feedback-nova-compare-to-pictures.md) — THE method: plain grey model vs Nik's pictures (grey_studio side/front/rear), same scale, close crops, by eye, one area at a time; no smoothing/pipeline 'non-fixes'
- [Check blueprint AND photo](preferences/feedback-check-blueprint-and-photo.md) — Nik 2026-10-26: cross-check traced drawings against the photos through the solved camera before trusting either
- [Concise, report at end of turn](preferences/feedback-concise-end-of-turn.md) — short messages; at turn end: what was done + a picture
- [Nova: shell only](preferences/feedback-nova-shell-only.md) — Meshy route: ONLY make the shell; never recolour/paint/retexture or export to AC unless Nik asks
- [Comfy MCP](pc-setup/comfy-mcp-reminder.md) — registration removed 23 Dec (unused, no ComfyUI workspace); entry backed up on D:, how to restore in the file
- [Knowledge sync to GitHub](pc-setup/knowledge-sync-to-github.md) — memory auto-copies to Claude- repo knowledge/ via global Stop hook (2026-11-06)
- [Ratty's4Skin Generator](projects/ac-skin-generator-project.md) - no-AI livery app for any AC car (D:/Claude/Claude-/ac-skin-generator); v1.17.2 installed on D: (23 Nov); open: friend's Accord lamps, logo shrink-back; test with tests/nik_test.py, GUI checks not DPI-aware; status log at the end of the file
- [Skin gen: test Nik's cars, no rebuilds](preferences/feedback-skin-gen-testing.md) - no random 30-car batches; test the cars he uses; build installer only for significant fixes
- [3D texel preview technique](pc-setup/technique-3d-texel-preview.md) - see/render cars from Python (kn5 reader, texel->3D map, quick ortho render); reuse for Blender work (UV/texture checks, photo comparisons)
- [Blender work project / kn5 study](projects/blender-work-kn5-study.md) — Claude- repo blender/: 112 AC cars measured + AE86 replica; WORKING method = PANEL_FIT_TECHNIQUE.md, checked with regress.sh; wing front corner done 30 Nov, NEXT = ledge strip ahead of arch; status log at the end of the file
- [Public repo claude-projects](projects/public-repo-claude-projects.md) — cleaned public mirror of Claude-; auto-updated by a Stop hook (publish_public.py --auto), never commit to it directly
- [FreeCAD AI MCP](pc-setup/freecad-ai-mcp-setup.md) — freecad-ai add-on installed 2026-11-10; MCP `freecad` at 127.0.0.1:3000/mcp, start FreeCAD via D:\FreeCAD-addons launcher first
- [Steward app](projects/steward-app-project.md) — AC incident-review app for Ratty's Racing; plan only (steward-app/PLAN.md), 5 open questions for Nik
- [Skin gen reminder 12 Nov](projects/skin-gen-reminder-nov12.md) - REMIND NIK: logo list mouse wheel only full screen; Corvette side-window tint on the windscreen; 13 Nov: alignment grid on the preview; window stickers unreliable (missing / inside only) - all for later, his choice
- [Skin gen reminder 16 Nov](projects/skin-gen-reminder-nov16.md) - REMIND NIK: edit skins (1.12), 2D mode (1.13), interior (1.14) done; left: other sims
- [Watch long runs myself](preferences/feedback-watch-long-runs.md) — every long background run: timeout + Monitor for stall (log quiet 5 min) / errors / finish; Nik had to ask about a 15-min hang (17 Nov)
- [Subagent models](preferences/feedback-sonnet-for-research.md) — Haiku menial, Sonnet code/research/review, main session finalises (Nik 15 Dec)
- [Kit edge fixes: measure first](preferences/feedback-kit-edge-fixes.md) — small fit fixes should be quick: print the local vertices/gaps + toggle parts before changing anything; v43 recipe (Nik 23 Nov)
- [AC: native way first](preferences/feedback-ac-native-first.md) — ksanim/ext_config + check how installed mods do it BEFORE Lua hacks (horn gesture, 25 Nov)
- [Tool denials are not Nik declining](preferences/feedback-no-false-blame-tool-denials.md) — 'user_denied' with no dialog on screen: say what the tool returned, investigate, find another route; never 'you declined' / 'I can't' (Nik furious 30 Nov); standing permission to access what's needed
- [Say which plan step](preferences/feedback-say-which-plan-step.md) — every update on a planned project names phase + step + whether there's anything to see (Nik 30 Nov: couldn't tell what I was doing)
- [Minimal PC use](preferences/feedback-minimal-pc-use.md) — computer use eats Nik's usage limit: headless routes first, few small screenshots (1 Dec); 8 Dec: release PC when idle; 7 broad Opus workers burned 2 usage windows for 0 commits - narrow briefs, 1-2 workers max
- [AI Hub image bridge (#48)](projects/ai-hub-image-bridge.md) — 'generate an image' = aihub-images MCP request_image -> ChatGPT via Codex, automatic (installed 8 Dec); first real image waits for Codex limit reset 10 Dec 07:39; ChatGPT chat itself can't be automated; mailbox A+C installed e9b7dc3 (GitHub channel = hub #51, ChatGPT round trip passed 9 Dec; Work/Cowork test replies pending); in Code use aihub-images tools (aihub-mailbox = cowork, denied)
- [Skills: photo to car](pc-setup/skills-photo-to-car.md) — photo-measure, blender-scripted-build, car-from-photos (23 Dec 2026, from the Nova v4 work); masters D:/Claude/skills, linked into ~/.claude/skills, copy on Claude- main skills/
- [Ford Capri Mk3 project](projects/ford-capri-project.md) — RHD Capri model from photos, repo D:/Claude/ford_capri_mk3; 23 Dec 2026 21:12 PAUSED till usage reset: step 4 grey body nearly done, resume from the top of docs/CAPRI_NOTES.md
- [Skill: car to Assetto Corsa](projects/skill-car-to-assetto-corsa.md) — built 23 Dec, 28 Dec + behaviour checklist: use it for any car going into AC (car_check AND car_cabin before installing; car_photo = game pictures of any car, kn5_slim = lighter model, both 29 Dec); first real use = Nova v4, only when Nik says so; no skill from the old panel/kit work
- [Unreal survival game](projects/unreal-game-project.md) — Dead Road: repo D:/Claude/DeadRoad (never push), test copy D:/ClaudeData/tmp/deadroad/proj, playable D:/Claude/DeadRoad_Play; 26 Dec 08:30 version 7 + ivy + loading screen, whole game now in the real project; 28 Dec: share copy exists, GPT and Grok changed DeadRoad_Play directly (never overwrite it blind); read the end of the file + Tools/NOTES.md
- [Wipers: WTCC recipe first](preferences/feedback-wipers-wtcc-first.md) — Nik 28 Dec: read AC_Wiper_Project + a working car's ext_config before any wiper work; windscreen [WIPERS_TRACE_...] goes last; test from the cockpit
- [Civ 5 mod: Bigger Is Better](projects/civ5-bigger-is-better-project.md) — Jay's repo WaypointRemote/Bigger-is-better, hub = issue 4; 'waypointremote github' for Civ 5 means this one; hotseat works, reload test open (29 Dec)
