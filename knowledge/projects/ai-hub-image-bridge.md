---
name: ai-hub-image-bridge
description: "ai-hub #48 (image bridge to the hub's local task runner) - claimed 8 Dec; phase 1 = #28 Windows acceptance done (PR49); phase 2 next"
metadata:
  node_type: memory
  type: project
  originSessionId: a813767a-e3ab-4976-b237-1aa535195865
  modified: 2026-12-08T22:23:27.025Z
---

ai-hub issue #48 (Nik said "Yes, start" 2026-12-08 22:19): extend the hub's Local Task Runner (task-runner/, issues #12/#28, PRs #13/#26) with an image-request bridge (MCP tools request_image / get_image_status / retrieve_image, shared non-C asset folder, PNG checks, manifest); manual ChatGPT route if the subscription has no supported API; £0 spend, no install/merge without Nik.

Phase 1 DONE 8 Dec: #28 native acceptance at 81c93a6 passed 4/4; fixes (is_reserved removed in 3.15, compile RecursionError/MemoryError crashed the scan, Ctrl+C) + test_windows_native.py in draft PR #49 (branch claude/runner-windows-acceptance -> work/local-runner-review). Reports on #28/#12/#48.
Workspace: D:\ClaudeData\tmp\hub48 (runner = git worktree of D:\ClaudeData\tmp\ai-hub). Set TEMP/TMP there when running tests.
Phase 2 DONE 8 Dec: official docs = Codex CLI + ChatGPT sign-in can generate images (plan limits, not money); bundled codex 0.174 at %LOCALAPPDATA%/OpenAI/Codex/bin/<hash>/codex.exe has image_generation stable+on; exec image path undocumented. Built manual ChatGPT route = image-bridge/ (MCP stdio, CLI, PNG checks), draft PR #50 stacked on #49, 21 tests OK.
WAITING ON NIK: approve bridge folder (proposed D:\AIHub\image-bridge) + MCP registration for a real greengrocer test; decide whether a Codex route is allowed (launches a Codex agent).
Hub access via git token + curl, see [[feedback-roblox-publish-fast]].
