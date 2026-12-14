---
name: roblox-road-to-everything-project
description: "Roblox life/driving/property game (working title Road to Everything) - private folder Claude-/road-to-everything; Phase 3a car drives, DEV game on Nik account Nickle1019 (30 Nov); Studio MCP + Rojo workflow facts"
metadata:
  node_type: memory
  type: project
  originSessionId: bb2ce058-4b6f-4c60-82b5-115cf3825f7f
  modified: 2026-11-30T12:36:00.461Z
---

Started 2026-11-30 from Nik's ChatGPT master plan. Folder `D:\Claude\Claude-\road-to-everything\` is EXCLUDED from the
public mirror (publish_public.py EXCLUDE) - Nik: keep private, never push to the public github.

REMIND NIK about the analytics plan (docs/design/2026-12-01-analytics-plan.md) once testing is over (Nik 1 Dec 23:03). Game is NOT public yet - only a few testers.

DECIDED by Nik 1 Dec 21:34: players START ON A BICYCLE (not a car): simple, faster than sprint, slower than the slowest car, parked outside their house on first spawn with a "this is yours" pop-up; cycling uses energy faster (more food/water, more work = retention). Also wants optional tutorial pop-ups for first play and at shops etc. Phase 3b design in progress.

LESSON 1 Dec: Studio play tests run under Nik's account; they used to load his LIVE profile and kick him from the public server (ProfileStore session steal, error 267). Fixed: Studio uses store PlayerData_Studio. Never assume Studio tests are isolated from live players.

State 1 Dec late: place v12 (fixes from Nik's test: sprint, fridge 30, map waypoints, signs, windows, lamps, solid houses). NEXT per plan = Phase 3b Vehicles (Nik's car wishes in IDEAS 13). Still open: DirectionRingSouth + DirectionLink signs stand on the drivers' right (no room on the left - need compact signs).

State 1 Dec night: jobs (depot parcels, warehouse boxes) + starter homes (interior rooms, fridge, tap, light switch) built + play-tested; place v11 saved, Nik publishes (Alt+P) himself; DevPlaceIds emptied while DEV place is public; mobile smoothness pass (shadows off on thin details, building StreamingMesh LOD, streaming radius 512) - real-device result unknown. Next: depot counter in front of a roller door; Welsh "Cartref" for Home needs Nik.

State 1 Dec evening: Phase 2 Tasks 1-8 DONE + Task 9 part 1 (needs slice, food stalls, car hire); place saved v8, NOT published - Nik publishes from the Studio window showing the town (a 2nd stale DEV window 7dfee871 is open - never publish from it) and makes it public for a test tonight. Left in Task 9: 70 mph streaming test, testers navigation, Nik review, final review. Ideas 10-12 (ads, go-karts, bowling) added.

State 1 Dec midday: PHASE 2 (town Swamarthen) in progress, plan docs/superpowers/plans/2026-12-01-phase2-swamarthen.md, ledger .superpowers/sdd/2026-12-01-phase2-swamarthen/progress.md (Tasks 1-2 done, Task 3 layout in progress). Nik 1 Dec: after the town he wants to PUBLISH AND TEST jobs, eating/drinking and housing = the first playable milestone (slice of 3b/4/5/6) - go straight there after Phase 2. Ideas list docs/IDEAS.md (Nik + daughter: build houses, own businesses, pets, emergency services, gang attacks, car upgrades/shop, bank with theft). ENERGY IS BACK (G7 revised 1 Dec: drains with exercise, recovers sitting/resting; still no sleep/beds). Audience 13+, no gore.

State 1 Dec 00:20: SERVER AUTHORITY ADOPTED (Nik agreed; live test passed: 0 mispredictions, +0.02 ms/car). AuthorityMode=Server is in the Rojo project files; DEV published that way. Live tests: set GameConfig.DevLiveVehicleTest=true, publish, join with Start-Process 'roblox://experiences/start?placeId=99794120798981', read tools/studio/read_live_tests.luau, set false + republish (no screen use - Nik asked to keep PC use minimal). Next: Phase 3a.6 Nik drives (PC + phone), then Phase 2. Phase 0 complete; Phase 1 BUILT (saving via ProfileStore, money, items, interaction prompts,
test pay board + vending machine, HUD + toasts), all automated P1 tests pass; waiting on Nik's manual P1-02/P1-03
phone/P1-12. Nik decisions: all proposals accepted, child friendly (target label Minimal), energy back since 1 Dec (no sleep),
word-list names (no typed text others see). Next after Phase 1 = Phase 3a driving prototype on a grey-box track.
Read TODO.md + DEVELOPMENT_LOG.md first.

Workflow facts:
- Tools via Rokit, `ROKIT_ROOT=D:\Claude\_tools\rokit` (user env var). `bash tools/check.sh` = format/lint/types/Lune tests.
- `rojo serve dev.project.json` (port 34872) + Rojo plugin "Connect" in Studio (Plugins tab).
- Studio MCP: `Roblox_Studio` in ~/.claude.json (cmd /c ...\Roblox\mcp.bat), loads in NEW sessions;
  `python tools/studio_mcp.py luau Server|Client|Edit <code|@file>` works in any session. execute_luau gets its own
  module copies -> read live state via `ServerStorage.DevProbe:Invoke()`.
- DEV experience "Road to Everything [DEV]" (since 30 Nov 18:00) on NIK'S account Nickle1019: universe 10780052926,
  place 99794120798981 (= GameConfig.DevPlaceIds), Studio API access on, Team Create off, AI data sharing off,
  Studio MCP "Data access" OFF (Studio turns it on with the MCP switch - turn it off again). Old copy on the son's
  account JoeJoeW1911 (universe 10779986772) = unused, private. Group later via official user->group transfer.
- MCP switch: Assistant panel (toolbar knot icon, top right) > ... > Settings > MCP Servers; per account.
- Two-player tests: Test dropdown 'Server & Clients' + spinner to 2 (typing '2' triggers a Studio shortcut), stop with the red (!) button; tools/studio_multi*.py; lag via settings().Network.Inbound/OutboundNetworkMinDelayMs in the client.
- Computer use: confirm someone is at the PC before request_access (earlier requests came back user_denied unseen).
- 2-player tests: Studio test dropdown "Server & Clients" + count 2 via computer use, then `tools/studio_multi.py`;
  set dropdown back to "Test" after. Kicked test players leave a "Disconnected" dialog that blocks the next play.

**Why:** Nik demands tested-in-Studio completion, accurate docs, no "I can't".
**How to apply:** install only on D: ([[feedback-no-c-drive-scratch]]); all subagents Sonnet 5.5
([[feedback-sonnet-for-research]]); tool denials are not Nik declining ([[feedback-no-false-blame-tool-denials]]).

7 Dec programme (Nik: continue ChatGPT's 5-6 Dec work, 6 phases; update ai-hub issue #47 via `git credential fill` + curl, the GitHub MCP gets 404 on ai-hub): worktree D:/Claude/claude-worktrees/integration/road-to-everything, branch claude/swamarthen-integration (no merge to main / no publish without Nik). Phase 1 done (fd1161b). Phase 2 characters DONE + pushed 7 Dec (c96f427 NPCs, 718ce13 counters at ShopFixtureKit.CounterTop 2.92; the town is BAKED in build/Swamarthen-claude-integration.rbxl by edit-time builders, so source fixes also need a tools/studio fit script). NEXT = Phase 3 working shops. Unit 2 shop pilot exists only in the place file.

**7 Dec 2026, Phase 3 progress:** the three High Street walk-in shops (TownShop HighWestN1.1, Bakery N2.1, Cafe N3.1) are fitted into the local Studio place (`build/Swamarthen-claude-integration.rbxl`, worktree D:/Claude/claude-worktrees/integration, branch claude/swamarthen-integration, commit 0ed9eef). Fit script `tools/studio/fit_high_street_shops.luau` (archive in ServerStorage.WalkInOriginals, ROLLBACK flag). Gotcha: command-bar `require` caches modules all session, so Studio scripts must require `ReplicatedStorage.Shared:Clone()` to see Rojo-synced edits. Full status + next steps: top entry of road-to-everything/HANDOVER.md.

**7 Dec 2026 barber decisions (Nik):** Barber = next game business (PR91 package, HighEastN1 walk-in). Hair/beard = real free Roblox catalog items applied in-game (list every ID for Nik to check; never invent IDs). Cutting animation: Nik approved uploading it to his account as a free animation asset when ready.

**7 Dec 2026 evening: BARBER OPEN** (commits 9e1f23a, 47a1faf, 3f904ee, handover 61e3524; place saved, not published). Haircuts = 14 free Roblox hair styles x 4 colours + shave (Definitions/Haircuts), BarberService/BarberController, Appearance profile section, cut animation rbxassetid://139359753521090 on Nik's account. Gotchas learned: the place runs AuthorityMode=Server, so client Sit/Jump/ChangeState never unseat on the server (use a server remote; real Space key works); a ProximityPrompt can only be triggered by InputHoldBegin when it is the one currently SHOWN (camera-facing choice); Studio mouse-input coords = GUI AbsolutePosition coords (screenshots are scaled ~76%); classic hair is often catalogued as a Hat (match catalogue name "Hair"); non-colliding linings let the camera sit inside ceilings. NEXT = PR93 + PR88-90/92 packages, then Phase 4 bowling. Open for Nik: beards (no free Roblox beards), "own hair back" option.

**7 Dec 2026 late: PR93 step 1 = TOWNSFOLK WALK THE HIGH STREET** (52d5aef, 34ac7fe; place saved). PedestrianRoutes/PedestrianClearance/PedestrianService: up to 5 physical R15 walkers on the west footway, visit Town Shop/Bakery/Cafe, leave with bag/cup; collision groups Pedestrians (world only) + new Vehicles group for player cars/bikes. Gotchas: NpcKit rigs come out in FallingDown - call humanoid:ChangeState(GettingUp) on release; SetNetworkOwner errors under AuthorityMode=Server; car regression = temporary GameConfig.DevLiveVehicleTest + ServerStorage attr DevLiveTestInStudio (revert both). Nik's GPT artwork bundle saved to D:\Claude\Swamarthen_Artwork (8 packs extracted, unused yet). PR93 construction/merchant/deliveries NOT started.

**7 Dec 2026 night: PHASE 4 step 1 BOWLING DONE** (commits 559a995 + dba1e33, place saved, not published). Swamarthen Bowling = the MARKET HALL (clock-tower building, origin (69.75,0,-235.95) facing W) hollowed: real 16x14 doorway, 6 lanes, reception + LANES board, snack bar (town food till), 2 NPC staff. PR88 adapted: BowlingSessions (multi-lane, 1-4 players, tickets, 0.4 s release window), BowlingHallLayout, BowlingHall builder, BowlingService rewrite, V2 remotes. Backup BACKUP_before-bowling-hall_*.rbxl. Not tested: 2 clients, mobile, a snack purchase, animation. Old Estate Road terminals are now signposts - remove only on Nik's OK. PR93 blocked on PR94 receipts. Gotcha: under Server Authority move test characters from the Server datamodel. RESUME = top entry of HANDOVER.md.

**8 Dec 2026 early: CHECKPOINT (PR106) integration, steps 1-3 DONE** (5c04862, 2d254ad, 6301520; cloud place = "Road to Everything" itself, saved v59, not published; Hub #47 comment 7506616087). Bowling delivery anim 90557065193866; signage (4 fascias + 20 To Let cards, fit_shop_signage.luau); shelf products in Nik's packaging art (ProductPacks module, fit_shelf_products.luau, 16 image ids in the module). Gotchas: Studio 3D view captures BLANK WHITE when unattended (HUD renders) - verify visuals with tools/art/render_shop_shelves.py on exported part JSON; ContentProvider:PreloadAsync on bare id STRINGS reports Failure for images - preload ImageLabel instances; MCP luau output capped at 100k chars; WedgePart slope rises to +Z (back) and faces -Z/up. Order left: retail PR98/99, pets PR102-106, motor PR89/92, careers PR90/96, construction PR93/95, PR101, PR100 audit, two-client bowling.

**8 Dec 2026: checkpoint step 4 (PR100 visual audit) DONE** (bba144c..87f344b, handover 1da9482; cloud v63; Hub comment 7509244042). Visible z-fighting seams 7,958 -> 0, measured by tools/studio/audit_town_visuals.luau (coincident differing faces that are actually visible). Source kits seam-tested over every row/landmark/overlay (Town/SeamCheck). Place fits = tools/studio/fit_*_seams.luau (DRY/APPLY/ROLLBACK). Gotchas: GetPartBoundsInBox skips CanQuery=false parts (use your own grid); running stylua over tools/ reformats unrelated scripts - revert them. Next: two-client bowling, PR101, remaining PRs.

**8 Dec 2026 owner decisions** (DEVELOPMENT_LOG.md top entry): save format v2 approved (backup + migrate copies + rollback first); Claude drafts all new prices (Nik may change) -> docs/design/2026-12-08-price-list.md; supplier wholesale £1 (no pence wallet); no beards; own-hair-back yes; remove old Estate Road bowling terminals; Claude drafts clothing list.

**8 Dec morning: decisions carried out** (cloud v65; 211cd0f): old Estate Road bowling removed; barber own-hair (free) Play-tested; SAVE FORMAT v2 live in source (FeatureJournal/FeatureCommit, PlayerDataService.NewTicket/CommitFeature/AwaitFeatureReceipt; DATA_SCHEMA 2a); save backup at D:/ClaudeData/backups/road-to-everything (off-repo, has user ids); price list docs/design/2026-12-08-price-list.md. Gotcha: DevProbe "FeatureTest" exercises v2 in Play (execute_luau require gets separate module copies). Next: pet shop PR102 on v2.

**8 Dec (Nik): pricing is Claude's call** (set prices without asking; Nik may change later). Only market-hall bowling exists now (all old bowling removed, cloud v66).

**8 Dec 09:10: PUBLISHED at Nik's request** (save v2 now live). Nik rule until public release: every update I apply/publish resets each player's money to £2,000 wallet / £0 bank (TestReset keyed to game.PlaceVersion; items kept); turn off with EconomyConfig.ResetMoneyOnUpdate=false at public release. Publish = computer-use Alt+P in Studio, confirm via Open Cloud GET /cloud/v2/universes/10780052926/places/99794120798981 updateTime.

**8 Dec afternoon: Phase 5 step 1 PET SHOP done** (21a0220, cloud v68, not published): HighEastN1.2 walk-in + home pet room + care, Play-tested on the real Studio DataStore. Studio Play uses Nik's REAL save - snapshot first and put it back with dev-only `DevProbe:Invoke("Restore", userId, {Section=copy})`; MCP execute_luau has its own module copies, so read state via DevProbe "Data". Next: retail stock PR98/99.

**14 Dec 2026: Job 08 (scheduled run) in REVIEW** — branch `claude/job08-npc-life` (off 07a f473ca9, head 2596391), cloud **V97** saved unpublished. Town-wide townsfolk: PedestrianRoutes.BuildStreets (residential pavements from Homes + roads) + PedestrianService multi-area (residents out of/into front doors, greengrocer visits, cafe/bakery dining with give-way, sidestep-pass, distance budgets 14/5). Parity tool: `python tools/source_parity.py` vs `tools/studio/source_parity.luau` (FNV; Luau needs split multiply). Studio has no Rojo link: install via multi_edit / ScriptEditorService:UpdateSourceAsync. Open: corner-shop loop (Unit 2 counter is outside the unit), bench blocked by a bin, no bowling/depot walkers, player anims only code-audited, no multiplayer/device runs. Scheduled sessions cannot switch to opusplan (set_session_model refused).

- 2026-12-14 10:49 UTC: **Job 08a HUD overhaul PUBLISHED v101** (branch claude/job08a-hud @ bed0a655 + handover, not merged to main; rollback V100). Untested: real controller/devices, box job. Do not start Job 09 without Nik. Device-sim tip: user_mouse_input x is offset by the phone's side safe area (~47 on A06) and instance_path clicks land wrong there; controller keys arrive as keyboard so pad bindings can't be tested from MCP.
- 2026-12-14 16:29: **AFON MARINA PUBLISHED v111** (branch claude/landmarks @ f801323e, not merged; rollback v109). South bank opposite town quay; fit tools/studio/fit_marina.luau. Lessons: Roblox GLB import drops baseColor + merges tinted textures (restore by Mat attribute); Codex shells need DoubleSided; terrain Water won't overwrite solid cells (FillRegion Air first); Studio publish = dismiss Rojo toast, click Studio, Alt+P, confirm via GET /assets/v1/assets/{placeId}/versions (published:true). Next: phone perf (lite+LOD), fish fins, device tests. Terrace Pilot V1 zips waiting in Swamarthen_Artwork/terrace_pilot_v1.
- 2026-12-14 19:20: CASTLE INTERIOR job in progress (claude/landmarks 51235690, Studio v113 saved NOT published; live v111). Structure fixed + stairs walk-tested; furnishing kit v2 with original PBR maps (Nik: "more wow, not minecrafty" -> textures/cloth folds/curves like Codex/ChatGPT pilots); great hall + throne room dressed. RESUME from HANDOVER.md top entry (rooms left, lectern text, night, perf, check.sh).

14 Dec 22:01: JOB 07/07B PUBLISHED v119 (branch claude/job07-town-overhaul, not merged): all 335 terraces on generated terrace kit (tools/art/job07_terrace.py + fit_terrace.luau), all 30 shops on Town Shop 09a front (fit_shops.luau; awnings need MeshPart.DoubleSided; vacant = To Let card on fascia). Resume notes docs/job07/PROGRESS.md. Open: SLIM/ProceduralModel tests, grass shadow cost, vacant interiors plain.

14 Dec 22:23 NEXT CASTLE JOB (Nik's 7 screenshots): signs half-buried in pillars/walls (text cut off), flat signs on curved tower walls sticking out, a tower window glass slab cutting through wall/ceiling over the stair landing, black/dark-green flat 'glass', cloister pointed arches filled with solid panels. Root cause: placed by coordinates, never checked against real surfaces. Fix: automated flush/clipping check of every sign + window against visible surfaces, then rebuild failures and judge by eye. Nik 22:25: castle signs only where needed + matching the rooms (too many signs now). Fountain hidden: cloister arches filled with solid panels -> open them so the fountain shows. Nik 22:26: REMOVE the cloister arch walls entirely (not just open them); fountain overhaul: bigger, fancier, much better graphics (smooth modelled, no blockiness).
