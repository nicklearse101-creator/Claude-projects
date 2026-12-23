---
name: ford-capri-project
description: "Ford Capri Mk3 3D model from photos - where it lives, what step it is on, open decisions for Nik"
metadata:
  node_type: memory
  type: project
  originSessionId: 38a035bd-b0f0-44d0-b6ed-f282f0f192d6
  modified: 2026-12-23T11:26:22.047Z
---

Nik asked on 23 Dec 2026 for an accurate Capri Mk3 (exterior, interior, engine bay, underside, opening parts), RHD, no AC export yet. Project git repo `D:\Claude\ford_capri_mk3`; notes `docs/CAPRI_NOTES.md` (step, sizes, sources, estimates). Copy goes to Claude- main `ford-capri/` through the sparse worktree `D:\Claude\claude-worktrees\ford-capri` (push `HEAD:main`; do not switch the branch in D:\Claude\Claude-).

Status 23 Dec 2026, 21:12: PAUSED by Nik until his usage resets. Step 4 (grey body surfaces) nearly done, incl. the silver lower body under both bumpers that Nik noticed was missing. RESUME from the list at the top of `docs/CAPRI_NOTES.md` (rebuild, check, close-ups, one picture for Nik), then step 5 = cut panels. Decided 23 Dec: 1981-82 2.8 Injection RHD (Nik confirmed); paint left to Claude = single Crystal Green metallic. Nik asked for book dimensions to be used: they set the scale and are the referee (height 1310 vs 1298; length about 4420 vs 4439; width over rear arches 1736 vs 1698, the measured one is used, reasons in the notes). Lesson: a small fit error does not prove a line right, run `outline_check.py` and look. Still open: the workshop manual (needs his fordclub.eu sign-in), wanted for the engine bay and underside.

**Why:** Nik wants the plan approved before any modelling, the grey exterior shown before the interior, and one picture per section.
**How to apply:** read the notes file first; never publish the photos; uses [[skills-photo-to-car]] and [[feedback-nova-compare-to-pictures]]; never reuse numbers from [[nova-gte-project]].
