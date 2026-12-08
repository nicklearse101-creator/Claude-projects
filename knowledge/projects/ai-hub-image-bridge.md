---
name: ai-hub-image-bridge
description: "ai-hub #48 image bridge - INSTALLED 8 Dec: aihub-images MCP (request_image etc.) sends to ChatGPT via Codex automatically; first real image waits for Codex limit reset 10 Dec 07:39"
metadata:
  node_type: memory
  type: project
  originSessionId: a813767a-e3ab-4976-b237-1aa535195865
  modified: 2026-12-08T22:42:25.081Z
---

When Nik asks me to generate an image: call the `aihub-images` MCP tool `request_image` (route codex, default), then poll `get_image_status`, then `retrieve_image` for the D: path. Nik chose this 8 Dec ("Option 1": automatic via Codex on his ChatGPT plan, no manual steps). Standard ChatGPT chat can NOT be automated (no supported interface; OpenAI ToU ban programmatic output extraction) - don't offer browser-driving chatgpt.com.

Install: checkout D:\AIHub\ai-hub (branch claude/image-bridge, PR #50 stacked on #49), data D:\AIHub\image-bridge, MCP registered in ~/.claude.json mcpServers (backup D:\ClaudeData\tmp\hub48\claude.json.BACKUP-before-aihub-images). Owner CLI: python -I -B D:\AIHub\ai-hub\image-bridge\bridge_cli.py --root D:\AIHub\image-bridge list|send|show <id>.
How it works: background sender inside the MCP server (only while Claude Code is open) runs the Codex app's bundled codex.exe (%LOCALAPPDATA%/OpenAI/Codex/bin/<hash>/) `exec --ephemeral -s read-only -c features.image_generation=true`, API keys stripped; picks the new PNG from ~/.codex/generated_images, verifies, files on D:, deletes the C: copy. Usage limit -> whole queue waits until reset+1 min.

8 Dec 22:53 v0.3 installed pinned at 72f553b (D:\AIHub\INSTALLED.json): spend guard via codex app-server account/rateLimits/read (send only if allowance left AND no credits; never call rateLimitResetCredit/consume), 8 Dec 23:05 Nik chose allow_c_codex_home=true (C: exception, narrow: Codex home only; recorded on #48 comment 7534144769) -> sender ACTIVE once the limit resets. Was paused until Nik picked: codex_home = own D: Codex home (he runs codex login once with CODEX_HOME=D:\AIHub\codex-home) OR allow_c_codex_home=true. ChatGPT coordinator's plan on #48 22:45: steps 1-2 done; step 3 = ONE live attempt after reset; step 4 = general mailbox design - handled in ANOTHER session (Nik 23:08), not mine. Session closed 23:08 with handover note on #48.
STATUS 8 Dec 22:45: Codex plan limit hit until 2026-12-10 07:38. Greengrocer test request img-20261208-224140-da37010b queued (waits until 07:39 UTC 10 Dec). UNVERIFIED with a real image - first real run may reveal: actual generated_images layout, size support for non-standard shapes. Check it after the reset and report on #48.
8 Dec 23:15: fresh-session check PASSED (tools load + answer). Step 4 DONE as proposal: image-bridge/MAILBOX_DESIGN.md + mailbox_mock.py (mock, 5 tests), commit 7f44de5 on claude/image-bridge (installed copy still 72f553b), reported #48 comment 7534221356. Owner to pick option A (mailbox+views, recommended) / B (+Codex text) / C (+GitHub mirror) - build nothing until he picks.
8 Dec 23:22: OPTION A BUILT + INSTALLED (d23a290, Nik: 'build it all in now', incl. ChatGPT Work + Cowork). Mailbox in D:\AIHub\image-bridge\mailbox, status.html there; MCP --as identity; registered in ~/.codex/config.toml [mcp_servers.aihub] (--as work,chatgpt,codex --no-auto) and Claude app config %LOCALAPPDATA%\Claude-Data\claude_pzs8sxrjxfjjc\claude_desktop_config.json mcpServers.aihub-mailbox (--as cowork --no-auto); backups D:\ClaudeData	mp\hub48\BACKUP-configs-before-mailbox. Test msgs to work + cowork waiting - UNVERIFIED whether Work mode / Cowork load the tools. The OpenAI desktop app = Appx OpenAI.Codex (ChatGPT + Codex in one; Work mode in new chat uses plan allowance). B/C not built.
Earlier: #28 runner acceptance done (PR #49, 2 fixes). Workspace D:\ClaudeData\tmp\hub48 (dev worktree of D:\ClaudeData\tmp\ai-hub); set TEMP/TMP there for tests. Hub access via git token + curl, see [[feedback-roblox-publish-fast]].
