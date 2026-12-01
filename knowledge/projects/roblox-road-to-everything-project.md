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

State 30 Nov night: Phase 3a.5 Server Authority experiments done in Studio (SA uses impulses + in-step gravity correction; classic VectorForces; both modes in one codebase, AuthorityMode switched in Studio only - ALWAYS set back to Automatic before publishing); next = live private-server SA test (needs Nik or his OK to drive Roblox Player), then classic-vs-SA decision. Nik drove it: arrows = camera only, chase camera behind car (done). Phase 0 complete; Phase 1 BUILT (saving via ProfileStore, money, items, interaction prompts,
test pay board + vending machine, HUD + toasts), all automated P1 tests pass; waiting on Nik's manual P1-02/P1-03
phone/P1-12. Nik decisions: all proposals accepted, child friendly (target label Minimal), NO energy/sleep system,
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
