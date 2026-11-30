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

State 30 Nov midday: Phase 0 complete, every P0 test passed in Studio. Nik accepted all proposed decisions ("go with
your decisions"). NEXT = Phase 1 (TODO.md 1.1 ProfileStore/SaveService ...). Read TODO.md + DEVELOPMENT_LOG.md first.

Workflow facts:
- Tools via Rokit, `ROKIT_ROOT=D:\Claude\_tools\rokit` (user env var). `bash tools/check.sh` = format/lint/types/Lune tests.
- `rojo serve dev.project.json` (port 34872) + Rojo plugin "Connect" in Studio (Plugins tab).
- Studio MCP: `Roblox_Studio` in ~/.claude.json (cmd /c ...\Roblox\mcp.bat), loads in NEW sessions;
  `python tools/studio_mcp.py luau Server|Client|Edit <code|@file>` works in any session. execute_luau gets its own
  module copies -> read live state via `ServerStorage.DevProbe:Invoke()`.
- DEV experience "Road to Everything [DEV]": universe 10779986772, place 83179487581627, Studio API access on,
  Team Create off. Studio account signed in: JoeJoeW1911.
- Computer use: confirm someone is at the PC before request_access (earlier requests came back user_denied unseen).

**Why:** Nik demands tested-in-Studio completion, accurate docs, no "I can't".
**How to apply:** install only on D: ([[feedback-no-c-drive-scratch]]); all subagents Sonnet 5.5
([[feedback-sonnet-for-research]]); tool denials are not Nik declining ([[feedback-no-false-blame-tool-denials]]).
