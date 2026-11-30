---
name: roblox-road-to-everything-project
description: "Roblox life/driving/property game (working title Road to Everything) - private folder Claude-/road-to-everything; Phase 0 COMPLETE 30 Nov, next Phase 1; Studio MCP + Rojo workflow facts"
metadata:
  node_type: memory
  type: project
  originSessionId: bb2ce058-4b6f-4c60-82b5-115cf3825f7f
  modified: 2026-11-30T12:36:00.461Z
---

Started 2026-11-30 from Nik's ChatGPT master plan. Folder `D:\Claude\Claude-\road-to-everything\` is EXCLUDED from the
public mirror (publish_public.py EXCLUDE) - Nik: keep private, never push to the public github.

State 30 Nov evening: Phase 0 complete; Phase 1 BUILT (saving via ProfileStore, money, items, interaction prompts,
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
- DEV experience "Road to Everything [DEV]": universe 10779986772, place 83179487581627, Studio API access on,
  Team Create off. Studio account signed in: JoeJoeW1911.
- Computer use: confirm someone is at the PC before request_access (earlier requests came back user_denied unseen).
- 2-player tests: Studio test dropdown "Server & Clients" + count 2 via computer use, then `tools/studio_multi.py`;
  set dropdown back to "Test" after. Kicked test players leave a "Disconnected" dialog that blocks the next play.

**Why:** Nik demands tested-in-Studio completion, accurate docs, no "I can't".
**How to apply:** install only on D: ([[feedback-no-c-drive-scratch]]); all subagents Sonnet 5.5
([[feedback-sonnet-for-research]]); tool denials are not Nik declining ([[feedback-no-false-blame-tool-denials]]).
