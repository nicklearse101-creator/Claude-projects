---
name: skills-photo-to-car
description: "Three personal skills made 23 Dec 2026 from the Nova v4 work - photo-measure, blender-scripted-build, car-from-photos; masters in D:/Claude/skills, linked into ~/.claude/skills"
metadata:
  node_type: memory
  type: reference
  originSessionId: 03045c06-c56c-4b3e-be96-265dbd56d5b9
  modified: 2026-12-23T18:24:10.317Z
---

Nik asked (23 Dec 2026) to turn anything reusable from the Nova session into skills. Use these for any car or part made from photos:
- `photo-measure`: solve_cameras.py, measure.py, trace.py, ruler.py, compare.py (general versions of the Nova's xcam/xline/ov tools; selftest.py prints PASS).
- `blender-scripted-build`: bl.sh build/shot/pick/clash, faults.py, kit.py, demo in `example/`.
- `car-from-photos`: order of work, which source wins, lessons, look-round list.

Masters: `D:\Claude\skills` (junctions in `~/.claude/skills` AND `~/.codex/skills`); copy on GitHub: Claude- main, `skills/`. Edit the masters, then copy and push. They have their own libraries (`.libs`) and per-PC settings (`scripts/local.env`), so they do not need the Nova folder.
For a friend: `D:\Claude\skills_share\car-skills.zip`, remade with `make_share.py` (leaves out LOCAL.md, local.env, libraries); new user double-clicks setup.bat. Tested 23 Dec 2026 on Windows with a pretend account; library download only dry-run; Mac/Linux untested.
Capri: Nik's three pictures are in `D:\Claude\ford_capri_mk3\reference\photos\nik_studio`; he starts that model in a new session.
Kit update 23 Dec 2026 (after the Nova's inside-out/see-through fixes): `bl.sh <project> backs [fix]` scans for holes and inside-out parts, `backing.py` second sides, `mitre()`, `whole()`, `rev()`; `xf`/`rbox` no longer leave mirrored parts inside out. Tested on the demo, planted faults and the Nova.
Known difference from the Nova's own `tools/nova4/kit.py`: `rbox` corner normals fixed (the Nova's flat box sides are tilted 21 degrees at the corners, so they look pillowy).
On Nik's claude.ai account (his ask, 23 Dec 2026): plugin `nik-skills` 1.0.0 = these three + roblox-publish-check + browser-game-to-roblox. It is a COPY: after changing any of the five, run `D:\Claude\skills\make_plugin.py <higher version>` and save `D:\Claude\skills_share\nik-skills` again with the SavePlugin tool. Settings > Plugins > Skills lists account skills only, not `~/.claude/skills`.
Related: [[nova-gte-project]], [[feedback-nova-compare-to-pictures]], [[blender-skills-cc-blender-skill]]
