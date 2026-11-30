---
name: feedback-no-false-blame-tool-denials
description: "A tool returning \"user_denied\"/blocked is NOT Nik declining - never tell him he declined something he never saw; investigate and find another route first"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bb2ce058-4b6f-4c60-82b5-115cf3825f7f
  modified: 2026-11-30T11:16:04.026Z
---

When a tool reports a denial (e.g. computer-use `request_access` -> `user_denied`) and Nik never saw a dialog, say
exactly what the tool returned, find out why, and get the job done another way. Never write "you declined" or
fall back to "I can't do that".

**Why:** 2026-11-30 Roblox project: request_access for Roblox Studio returned user_denied twice with no dialog on
screen; I told Nik it "was declined" and handed him manual steps. He was furious ("this 'I can't do that'
nonsense is infuriating") and has given standing permission to access whatever is needed for his projects.

**How to apply:** treat blocked tools as a problem to solve (settings, another tool, scripting, direct file/API
route) before asking Nik to do it by hand. Related: [[feedback-no-shit-jobs]].
