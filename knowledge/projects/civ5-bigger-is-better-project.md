---
name: civ5-bigger-is-better-project
description: "Civ 5 mod 'Bigger Is Better' = Jay's private repo WaypointRemote/Bigger-is-better, hub is issue 4; state on 29 Dec 2026: hotseat works, reload of the hotseat save untested"
metadata:
  type: project
---

Nik + Jay's Civ V happiness mod. Repo `WaypointRemote/Bigger-is-better` (private, Nik has write access, use git; the GitHub connector cannot see it). Jay owns the project and decides everything; follow its AGENTS.md: no mod code, DLL or SDK files in the repo. Discussion = issue 4. Codex does the tests on Nik's PC, Jay's own Claude answers there.
**Why:** when Nik says "waypointremote github" about the Civ 5 mod he means this repo, not ai-bridge ().
**How to apply:** read issue 4 and BASELINE_DLL_COMPATIBILITY_TEST.md first; push write-ups there, comment on issue 4.
- 29 Dec 2026: Codex's hotseat result (3 cycles + save with Gedemon's Custom Advanced Setup Screen v5, no MPPatch) was checked by me and published (commit 7d69c94 + comment with set-up advice for Jay's Claude). OPEN: reload the hotseat save after a full exit.
- Codex's work folder: `D:\Claude\Codex\2026-12-29\bib-baseline`. Its unpublished edit replaces the report from "No approved route" to "## Access only", which would wipe my section: tell Codex it is already published.
- Still to undo on Nik's PC after the reload test: Civ V windowed 1024x768, logging on, intro skipped; 7 old hotseat autosaves only exist in `bib-baseline\hotseat\before`.
- JAY DOES NOT OWN CIV 5: his Claude can only do work that needs no game. TEST_ENVIRONMENT.md in the repo (29 Dec, f998803) tells it how to build a stand-in with game facts and expected numbers; real-game runs stay on Nik's PC. Waiting for Jay's OK on that code and on a small test of storing a number with PreGame.SetGameOption. Nik wants advice only, not a local build.
- Windows PowerShell 5.1 64-bit cannot list a 32-bit game's DLLs; use PowerShell 7 or the SysWOW64 one.
