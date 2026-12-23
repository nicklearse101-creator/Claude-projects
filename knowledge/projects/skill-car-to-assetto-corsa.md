---
name: skill-car-to-assetto-corsa
description: "Skill built 23 Dec 2026 for putting a finished car into Assetto Corsa (method + 5 library tools: car_check, car_numbers, car_fill, static_ride, ac_log); first real use will be the Nova v4, only when Nik says so"
metadata:
  type: project
---

Nik said yes on 23 Dec 2026. Master `D:\Claude\skills\car-to-assetto-corsa` (SKILL.md, LOCAL.md, references model / physics / lessons), linked for Claude and Codex, on Claude- main, kept out of the public copy. Also on the claude.ai account in plugin nik-skills 1.1.0 (without script-library; after changing a skill run `skills/make_plugin.py <higher version>` and SavePlugin).
**Why:** the Sunbeam, Escort and Nova each relearned the same steps; the Nova and Capri are next.
**How to apply:** build on a staged copy, `lib.py run car_check` until 0 FAIL and every LOOK explained, then install. Limits come from the 138 Kunos cars.
- Trialled outside the game only (MiTo model on Abarth physics). Not yet used on a real car: the look, the sound and `static_ride` in the running game.
- Found while testing, not changed: the live `ford_escort_mk2_tuned` names 4 curve files for tyre compound 3 (Vintage GT70) that are not in its data (`__cm_tyre_perfcurve_front_3.lut` and three more); its front wheels sit 63 mm further out than the physics.
- No general LOD (distance model) tool yet; build one when the Nova needs it.
- Nik does NOT want a skill from the old 3D panel/kit work ("mostly a frustrating waste of time").
Related: [[nova-gte-project]], [[talbot-sunbeam-lotus-ac-mod]], [[escort-mk2-dtm-project]]
