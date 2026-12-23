# Next session: Blender Work / AE86 replica (handover, 2026-11-30)

**Start here (30 Nov): the wing's FRONT CORNER (over the headlamp) done** - the sawtooth crack and lumps are gone
(`blender/images/front_corner_v1_grey.png`: Kunos / 27 Nov / now). GEO_body 94.3 / 98.6 % within 1 / 3 mm (94.2 before).
- Kunos: the shoulder's rows (30/51/66/79/84/89 deg) run on round the front corner at nearly constant x and END ON the
  headlamp lip (piece 0's edge, y 0.6355; a second row 1.5 mm above at 0.637). `shoulder_build.py` now carries every row
  on, vertex by vertex (straightest mesh step ahead), to the lip; ahead of where row 30 ends (z30 = 1.8426) a station's
  profile starts on the lip.
- The roll narrows to 2.3 mm at the tip: 48 columns there rang in FreeCAD. Now a SKIRT (straight, along the first facet,
  direction smoothed along the car) carries each profile past its bottom edge, columns are counted from the gap side B
  (frozen spacing ahead of z30), and the face is TRIMMED on the bottom edge (`trim_outer` + new `trim_keep: 'high'` in
  panel_fit_freecad.py). With B at v0 FreeCAD's surface had 1.1 mm spikes all along B - keep B at v1 (last column).
- Lumps: Kunos's vertices wobble about the fair surface its NORMALS show. `corner_fit.fit_surface`: the front corner
  (z > 1.74) as ONE tensor B-spline (16 x 27 controls over station/column index) in a single linear solve - nodes held
  along the surface (tangent, w 1) and weakly along the normal (0.1), Kunos vertices (w 3), Kunos's interpolated normals
  S_i.N = S_j.N = 0 (w 0.02 = 1 deg ~ 0.1 mm; only on the face: not the skirt / fold), fairness; the gap-side fold's 16
  columns blended back to the grid (the spline can't hold the 135 deg fold). Lessons: normal-only rows let the surface
  SHRINK (anchor tangentially); per-node offsets = checkerboard; hard-pinning edge nodes brought lumps back.
- Trim edge: dense (1 mm) ahead of z 1.70 incl. the exact corner vertex, projected onto the fitted surface; saved as
  `edge_dense` and used as the SKIN's top outline too (else a hairline gap + 1 mm triangle at the corner).
- `wingskin_build.py`: the skin now runs forward under the shoulder to the lamp lip and the opening's rear edge
  (`lamp_edge`: piece 0's boundary round the opening), front vertices weighted x5 (else 1-2 mm proud along the lip).
- Scores: shoulder front-corner Kunos vertices median 0.10-0.15, max 0.83 mm (27 Nov: 15 mm, not covered); skin front
  median 0.22 max 1.1; shoulder/skin join gap median 0.06 / p95 0.15 mm (same as the existing join behind it).
- Checks used (D:/ClaudeData/tmp/frontreg): zb.py (isophote stripes, Kunos vs ours), bchk.py, chk.sh, offk.py, join.png.
- LEFT on the wing front (next): (1) the LEDGE strip ahead of the arch (y 0.568-0.607, z flare..1.7175) is still old wing
  faces - Kunos rows straight along the car (0.5985/0.5971/0.5957 soft crease, 0.5761, 0.570/0.5682 round under): a rows
  loft like frontband_build (new SIDE ahead of the front arch); (2) the flare's blunt front end + the fragments at the arch
  top's front (z ~1.43); (3) the shoulder's rear-end crease (z 0.72); then front bumper streaks, GEO_hood_SUB2, audit.

## Handover 2026-11-27

**Start here (27 Nov): the FRONT WING rebuilt curves-first** (it was the car's worst part: the 10 Nov panel fit, sub-panels
split on a line 80 mm above the arch = the "crack at y 0.69", soft rounded flare, fit p95 up to 6.6 mm). Now four builds
(regress order: flare -> shoulder -> wingband -> wingskin -> wing; assemble.py clips the old wing under all of them):
- `flare_build.py` (+ `flare_score.py`, `./regress.sh flare`): Kunos's arch flare = edge, inner round (3 rows ~3.7 mm
  apart: a corner vertex + a holding row each side), straight wall, outer round (3 rows) -> skin. Arch coordinates (a
  along a Catmull-Rom through the edge vertices, d in along stations turned onto Kunos's own column directions - at the
  rear they follow the body's horizontal lines, 11 deg off the edge normal), rows = ranks in topological column chains
  (shortest outward edge; at the front the rounds dive into the bumper-line corner), extra crease vertices to the nearest
  row level. Profile = the rows' facet polygon with its corners rounded (quadratic, arms shared by turn: continuous where
  the corner moves from row to row). Kunos flare vertices median 0.01, 98-99 % within 1 mm. Runs a 0.006..0.805 (front
  corner on the bumper line .. the ledge at y 0.2452).
- `shoulder_build.py` (`./regress.sh shoulder`): the wing's top roll: rows by normal tilt 30/51/66/74/79/84/89 deg (some
  partial) + piece 0's top boundary (the fold's return row into the bonnet gap, and behind z 0.72 the edge out to the
  door); stations along z >= 3 mm apart, columns 0.3 turn + 0.7 arc length (closer columns / stations made FreeCAD's
  interpolating surface ring: slivers). 97-98 % of its Kunos vertices within 1 mm.
- `wingskin_build.py` (`./regress.sh wingskin`): the side skin between shoulder, door edge, band, flare and ledge (Kunos:
  a sparse triangle net, no rows): ONE height field x(z, y), cubic B-spline 29x9, fitted to Kunos's vertices + the
  neighbours' edge columns (weight 25) + Kunos's INTERPOLATED NORMAL FIELD (weight 2). Through the vertices alone it was
  lumpy (isophotes wobble): Kunos's sparse vertex heights wobble, its normal field is fair; the two disagree by up to
  ~2 mm (normals win -> isophotes like Kunos's, vertices median 0.11 / max 2 mm). Judge with isophote stripes (WS_ZEBRA=1).
- wing band: `FB_FLARE` cuts the flare's footprint out of its outline (shapely on the outline, not triangle clipping:
  that left slivers and broke the boundary loops). Band + flare cover the band's Kunos vertices 96.4 % (band alone 93.9).
- assemble.py: old wing clipped exactly on the flare footprint and the skin outline (side view) + feathered; under the
  shoulder (edge-on from the side) by grid ownership (nearest shoulder grid point inside, within 8 mm).
- Whole car GEO_body 94.2 / 98.6 % within 1 / 3 mm (v5 92.5). Pictures (local): D:/ClaudeData/tmp/flare/wing_v16.png,
  wing_v14.png (top views), grid*.png; flare study D:/ClaudeData/tmp/flare, skin D:/ClaudeData/tmp/skin.
- LEFT on the wing (worst first): (1) the FRONT REGION ahead of the arch (z 1.40-1.88): the flare's front end ends as
  a blunt block (Kunos ramps the top face down forward into the wing front), the ledge above the bumper line (y 0.565-
  0.607) and the front corner fan (z > 1.70) are still old faces (front:b0 p95 6.6 mm), a seam at the skin's front edge
  z 1.70; (2) the BOTTOM below the flare's end: Kunos = a horizontal ledge at y 0.241 (piece 7, z 0.57-0.81) + a lower
  panel flush with the flare's top face (rows at y 0.2345 / 0.189 / 0.1845, x 712 / 692 / 690) - old leftovers there are
  a mess; (3) a small crease where the shoulder's top boundary turns out to the door (z 0.72); (4) the skin strip between
  the flare and the groove end (B-A) is fine but check; (5) the flare's body-crease band at the rear (Kunos's normals there
  ignore an 8 mm facet drop: our geometry follows its vertices - shading differs slightly, known).
- Then: front bumper streaks, GEO_hood_SUB2 (55 %), audit.

## Handover 2026-11-25

**Start here (25 Nov):**
- Rear band knee: the three REAL Kunos knee rows (ranked by height per station; the topology rows cross-linked at a mesh
  gap s 381-438) replace the 2B - A guess: one soft knee line by eye (12aab47).
- Quarter: a PARTIAL character line (kept by PF_LINE_SPAN) now merges into its nearest full line beyond its ends
  (`feature_lines`, merge_s -> band_s): it was extrapolated 370 mm and the side face b1 overhung the rear corner by up
  to 13 mm (64f9ded). The "8 mm corner face" in the audit was this.
- FRONT BAND (`frontband_build.py`, `frontband_score.py`, `./regress.sh frontband`, before quarter): the lower quarter
  ahead of the rear arch (piece 0 below Y_TOP, arch -> door, clip z -0.5) = the rear band's profile carried forward;
  its vertex rows run straight along the car. Rows -> centripetal Catmull-Rom THROUGH their vertices (a fair spline's
  outlier rejection dropped the cove's turn into the arch edge: 6 mm) -> per-station profile through all rows,
  resampled per segment by arc length -> one grid run past the region and trimmed on Kunos's outline (`trim`,
  `trim_any`). Ownership via rearband_build.band_owned (PF_NOBAND); quarter strips with a free side on a band take the
  band's real edge (PF_BAND_FOREIGN=1, PF_FOREIGN band=faces dirs; rearband/frontband now save faces). FreeCAD: a
  trimmed face fixed into a 2-face compound fell back to averaged normals (crinkle): the largest face is meshed.
  Results: Kunos vertices ahead of the arch 94.0 % within 1 mm (was 90.2), blotches and both hole-fill patches gone;
  quarter 83.4 / 100.0 % (was 80.6 / 97.9). Picture `D:/ClaudeData/tmp/tailseam/front5.png` (`front0.png` = before).
- LEFT here: the ledge's rear end (Kunos's skin climbs 5 mm up the ledge's end ramp; our band does not: white slivers in
  close-up, 3-4 mm); the band's arch-top tip (1 mm2 sliver dropped from the mesh); the quarter now has ONE line (b0 /
  b1): check b1 above the body line by eye.
- 25 Nov afternoon - AUDIT (`D:/ClaudeData/tmp/tailseam/audit.py`: every build's faces -> nearest Kunos triangle, area > 1 /
  3 mm): the "tail lamp-top 7 mm" was the HATCH's vertices (corner box with the hatch: 94.3 %, max 3.4). Real misses:
  front wing behind the arch, rear bumper end faces inside the arch (hidden, low priority), front bumper (by eye: blotchy
  and streaky). FRONT BUMPER: spec lam 1e-5 (rows smoothed harder along the sweep: fewer blotches) + face columns by
  arc length (94.1 -> 95.1 %); lengthwise streaks on the side REMAIN - tried and dropped (all worse): rows snapped onto
  vertex-row profiles, a full loft through vertex rows (Catmull-Rom; Hermite with Kunos normals), fair columns, band
  fairing, no PN lift. Needs a real method (ideas: the PN lift per row with crease-aware corner normals like
  rearband corner_normals; or loft lines grouped consistently along the whole sweep).
  WING BAND (`FB_SIDE=wing frontband_build.py`, `./regress.sh wingband`): the flat skin behind the front arch (raised band
  + ledge the wing's band fits smoothed away), triangles picked by "on the flat profile" (8 mm; the arch flare stands
  10-30 mm proud, same Kunos piece): its vertices 94.2 % within 1 mm (the wing build had 68.8 %, max 17). NOT YET USED:
  with its triangles left out, the wing's arch detection (panel_fit arch0: arch edge / centre / lip from the region's
  outline) sees the hole - sub-panels moved, r0:front:b0 0.95 -> 6.6 mm, FreeCAD hung meshing it (`WING_BAND=1
  ./regress.sh wing` to try). Fix: detect the arch on the full piece, then leave the band out of the fits only.
- AUDIT next (worst first): tail lamp-top edge (Kunos 7 mm from ours at y 778, x 416-629), rear / front bumper faces,
  tail plate panel, hatch; then whole-car assembly.

## Handover 2026-11-24

**Start here (24 Nov): REAR LOWER BAND built as one part** (`rearband_build.py`, `rearband_score.py`, `./regress.sh rearband`).
The tail | quarter seam under the lamps (x 0.45) was the symptom; the cause: Kunos's piece 0 (the whole side skin) carries
ONE profile below the body line from the tail centre round the rear corner to the rear arch (foot from the bumper edge
y 509, soft line ~518, KNEE 576-589, body line 604/609), and we built it in three separately fitted pieces (tail r1,
quarter r0w1 + the w0 corner bands): a 2-3 deg shading step at x 0.45, gaps and a hole-fill patch at the corner (quarter
band fits p95 2-4.6 mm, max 5-8). Now:
- ownership: piece-0 triangles below y 0.6097 (exact cut just above the body line's top row) behind z -1.475 =
  rearband; quarter and tail run with `PF_NOBAND=1` (load_mesh cuts the straddlers on the same plane); the tail's plate
  panel spine is now its own bottom edge (`spine_bottom`), the quarter runs with `PF_LINE_SPAN=0.2` (its lower lines now
  run arch -> door only: the 35 % span rule dropped them).
- sweep x 0.33 -> arch (left, right = mirror): station planes square to the band's bottom-edge plan line, rows top ->
  KNEE -> bottom by height (knee on a fixed column: `knee_rows`), PN-lifted, smoothed in local frames; centre strip
  |x| < 0.285 + transition faces (the band's top climbs 534 -> 608 at the plate panel's end) with 15 mm overlap data;
  arch end face.
- Scores (LEFT side: Kunos's band is not symmetric, right 304 vs left 251 vertices): sweep + end 100 % within 1 mm
  (median 0.1), centre 89 %; rear-corner box (tail + quarter + band) 90.3 % (was 83.5); tail own 94.7 % (was 93.6).
- **24 Nov later - rebuilt the DOOR way (curves first, `RB_METHOD=rows`, default):** Nik: "the sections are rougher than
  our initial door". Cause: Kunos's band is LOW-POLY (vertex rows 2.5-30 mm apart, long flat triangles, shaded smooth
  by its normals): sections through it sample facet chords (or PN bulges) -> blotchy. Now `class_loft`: Kunos's vertex
  ROWS from the strip mesh's topology (`vertex_rows_mutual`: each vertex's flattest edge ahead / behind, linked only when
  mutual - continuity tracking and per-triangle row edges swapped the close knee rows across the corner, where Kunos's
  mesh changes topology), grouped by kind (bottom 509, foot 519, mid ~550, body 604, top) and each kind ONE fair curve;
  the KNEE = a 5 mm LAND (three rows 2.5 mm apart at one depth): the two full-length rows (lower, middle) as fair curves,
  the upper edge = middle + (middle - lower); per station one centripetal Catmull-Rom through top, body, knee land, mid,
  foot, bottom; columns by height. Grey: smooth faces, one crisp knee line like Kunos (`images/rear_band_v1_grey.png`:
  Kunos / before / now). Scores: sweep + end 95.9 % within 1 mm (sections were 100 % but rough), left 93.1 %; whole car
  v5 GEO_body 92.5 / 98.6 % (v4 92.8 / 98.5). Tried: one smooth height field per band in (s, y, d) (vertices too
  sparse: 7 mm misses), crisp knee crease (double line), round through the apex (knee is a land, not a round),
  rounded polyline between rows (91.8 %), chordal Catmull-Rom (94.3 %).
- LEFT: (1) a darker patch low on the face round the corner: Kunos's real facet there slants down (its normals light it
  kinder); (2) small dark slivers where the band's top meets the lamp surround at the lamp's lower outer corner (a
  cross-build join: check with mesh_holes / build_joins); (3) the centre transition (x 0.29-0.33, 1-2 mm); (4) the
  quarter just ahead of the arch: body line / knee rows 1.3-2.3 mm worse (line detection); then the AUDIT: rear and
  front bumper faces, tail plate panel, hatch - every section-built face checked against the door standard, rebuilt
  curves-first where rougher (worst first).
- Also added (off by default, kept): `PF_SEAM_DATA` (fit Kunos vertices across an exact clip plane, not the cut chord
  points; tail +2 %), `PF_MASTER_BAND` / `PF_MASTER_ONLY` (master surface as tangent data across a cross-build seam:
  made the tail worse), `mirror_build.py`.
Pictures (local): `D:/ClaudeData/tmp/tailseam/corner_new.png` (vs `corner_old.png`), `band_var*.png`, `secov*.png`.

## Earlier handover (17 Nov)
**Start here.** HATCH in progress (report `blender/research/reports/Hatch surfacing.md`). The hatch is NOT a separate Kunos
mesh: it is GEO_body crease piece 2 + returns (pieces 4, 14, 22, 116/117), and the quarter's old "C-pillar" sweep (r1p,
r1x00, r1d0) WAS its side band. Built 12 Nov (`hatch_build.py` + `hatch_score.py`, `./regress.sh hatch` ~4 min): ONE U-shaped
sweep (side bands + tail roll, left half marched to the centreline and mirrored, symmetric to 0.0004 mm) + header + deck.
Lower corners rebuilt 13 Nov morning (faired spine, local-frame row smoothing, corner zone smoothing + vertex offset).
**Corner tab DONE 13 Nov midday** (commit 437585a): the U grid runs 15 mm past the outline (`extend_grid`, before the
corner refine) and is TRIMMED on the fair outline (`outer_trim`, FreeCAD `trim_outer`: structured mesh spread to v(u),
B-rep trimmed by a (u, v) polyline); the fair outline finds knees (`knees`, `fit_run`). Skin vertices median 0.154 mm,
**99.4 % within 1 mm** (tail 100 %), max 1.14 mm (header). Pictures `D:/ClaudeData/tmp/hatch3/corner6.png` (both tabs +
whole hatch vs Kunos), `mid_cmp.png` (Kunos / before / now). Left: a faint bend high on the side edge (was bigger).
**Returns DONE 13 Nov early afternoon** (`returns()` in hatch_build.py): glass-opening ring (piece 4, cut at x = 0) and
glass-bottom wall (14) as fold flanges (step + flange = two ruled strips sharing the fold curve), bottom return (22) as
one strip, the 2 mm tab corner bits (116 / 117) as corner fills; each side on the skin = the skin's BUILT edge
(nb_name 'hatch:'). Left halves built, right halves MIRRORED in the FreeCAD stage (`mirror_of`): symmetric exactly.
Kunos vertices within 1 mm: ring 100 %, wall 100 %, bottom 96.8 % (2 vertices 1.2 mm at the tab), corner bits 100 %.
Watertight (`mesh_holes.py ... 0.3 --fill`): 12 pin-holes <= 10 mm at strip ends / corners fan-filled; open = the real
edges (glass side of ring and wall, bottom return's lip, pillar sides to the gutter, header top to the roof strip).
NEXT (in order):
- **Deck / U step** beside the lower glass corners: 0.4-0.7 mm over ~100 mm each side (old: also in the 13 Nov morning
  build). The U's top band there is ~0.5 mm off Kunos's deck; weighting the U band as deck data did not fix it (deck
  then 1.4 mm off its own vertices). Close it at the sewing / assembly step, or rebuild that end of the U's top band.
- Header / pillar-top join: plane cut + fitted header; looks clean in grey, header max 1.1 mm; header mirror 0.19 mm
  (fit_panel is not symmetric: fit the left half and mirror, as the returns).
- **Quarter switch DONE 17 Nov**: the quarter step builds with `PF_NOHATCH=1`, spec `w0 'rall!0'` (no `pillar1`); faces
  on the hatch 13075 -> 2 triangles. Its two real joins with the hatch take the hatch build's edges: gutter strip r5
  (chain run -> foreign prefix `hatch/`, 185 of 215 edge points within 0.1 mm) and the bottom face r9 (outline points
  Kunos shares with the hatch snapped onto the hatch build, `PF_HATCH_BUILD`; its outline now within 1.1 mm of Kunos's).
  Remaining 2-5 mm next to the hatch = real shut-line gaps (Kunos has the same).
- **REAR BUMPER first build 17 Nov** (`bumper_build.py`, `bumper_score.py`, `./regress.sh rearbumper`): its own Kunos
  mesh (GEO_rearbumper), exactly symmetric. One profile swept along a U plan line: 7 BANDS (crease pieces in profile
  order r1 top, r12 edge roll, r0 upper face, r21 + r20 groove, r0 lower face, r3 lower slope) from vertical station
  planes square to a spine (plan line of the r1/r12 edge), each section split into runs per piece, resampled evenly
  between its crease points, all rows smoothed together in local frames (hatch `smooth_rows_local`), split back into one
  structured grid face per band ('rbump:r<piece>b<k>'). Sweep stops at the last full station; END faces per piece past
  that station's plane = fit_panel with the sweep's last rows as data, cut on the plane, mirrored ('rbump:r<p>eL/eR').
  Every other piece (inner lip, arch returns, mud flaps, recess) via `others()` = the 'rall' path (strips on the built
  edges by name prefix, fitted faces). Kunos vertices: bands 98.9 % within 1 mm (max 1.6), whole mesh 96.3 %.
  Generic baseline (w0 + rall) was 45.5 / 66.9 % area within 1 / 3 mm. Tried and dropped: band ends trimmed on the arch
  outline after a straight extension (outline 3 mm off the flaring face, trims invalid); partial stations towards the
  arch (rows kink and fold; `BB_TAIL`, off).
  Left: a thin slit where the groove ends (end faces r21/r20 vs r0's slot), a shading step at the sweep / end-face join,
  ~30 tiny pieces fail in fit_panel ('list index out of range', no outline wire), inner lip r5/r17 interrupted at
  x 0.34-0.55 (strip, check), mirror check max 20 mm (one-sided failed bits). Pictures `D:/ClaudeData/tmp/bumper/rb5.png`.
- NEXT: rear bumper touch-ups above, then the FRONT bumper (GEO_frontbumper_SUB2 + SUB0/SUB1: grille slots and
  indicator recesses interrupt the profile - sweep the bands round them, cut the openings), then sills. Watertight /
  sewing across builds at assembly.
1. Read this page (where we are, how to run, what's next).
2. `PANEL_FIT_TECHNIQUE.md`: the method that works, with every lesson we paid for (bottom of the file).
3. `ACHIEVEMENTS_REPORT.md`: the story so far (section 7 = the 10 Nov work on the door, wing and rear quarter).

Older background: `HANDOVER.md` (kn5 study tools and environment), `REPLICA_PLAN.md` (the full results log).

## Front bumper corner (18 Nov, morning)
- Front skin: whole mesh **93.5 %** of Kunos vertices within 1 mm (was 92.2), within 0.3 mm 76.6 % (was 70.3); by eye
  the face's horizontal streaks are gone and the corner seam (sweep / end face r0eL) is gone. Picture (local):
  `images/front_bumper_v3_grey.png`. Spec `front`: `pn=True, extend=0.12` (env BB_PN / BB_EXT override).
- **PN lift** (`pn_lift`, `pn_eval`, `pn_sample`): every station row point lies on a Kunos FLAT triangle; it is moved
  onto the curved PN triangle (Vlachos 2001: the cubic the triangle's vertex normals describe = what Kunos's shading
  shows). Sections through big facets sat up to the sagitta inside, differently per column: the streaks along the
  sweep. Median lift 0.24 mm, max 2.2.
- **Sweep run on** (`extend`): the face band no longer stops at the trim (where the flare r5 cuts into it); partial
  rows on to the spine end, the face band at the last full row's HEIGHTS (`station_rows(..., yfix=, s_full_max=)`),
  points the section no longer reaches (and the narrow top bands, whose sections mismatch there: a kink in the lip)
  = the last full row's profile slid with the row's nearest valid point; then each band face is TRIMMED by its own
  Kunos outline (`end_trim`: outline densified to 1 mm, projected into grid index space, per column the last row;
  columns with no outline point run the full length). FreeCAD: `trim` -> Part.Face(srf, polygon in (u, v)), points
  near the domain edge snapped onto it. The old end faces shrink to slivers past the last row.
- Tried: dense PN points as end-face data (no help: the end face wraps the top round and folds in its plane fit).
- FreeCAD stage: trimmed / holed grid faces now get EXACT surface normals: `face.tessellate()` + `getUVNodes()` - the
  nodes are NOT in the points' order (matched by position, 1e-4 mm); triangle-averaged normals shaded a fine crinkle.
  `srf.approximate` failing ('Surface not done') falls back to interpolate.
- Evening (leftovers): front skin **94.3 %** (max 2.7 mm), tail 92.2 % (was 90.9), rear unchanged 99.2 %.
  - flare edge: the band faces' trim ends are the MASTER edge for the other pieces (`PF._MASTER['bb:trim']`
    = segments, `PF_MASTER_TOL` 5 mm, new env read by fit_panel): r5 snaps 185 outline points onto it; gap median
    0.72 -> 0.16 mm, no daylight at normal distance (two ~1 mm hairlines in a 60 mm close-up at the rib).
  - `end_trim`: columns with no outline point BETWEEN columns that have one are interpolated (at the rib the outline
    runs over Kunos's bevel > 2 mm off ours: the edge jogged, the rib poked over the flare); light 5-bin average on
    the per-column ends (the medians zig-zagged: notches).
  - `fit_best` (others()): every fitted piece also over the plane square to its MEAN vertex normal, kept when p95
    < 0.8 x (r5 flare 3.9 -> 1.3 mm; tail + front SUB1 pieces too).
  - run-on rows: the top bands move straight on along the spine's tangent at the last full row (riding on the face
    band's top point they followed its jitter).
  - LEFT: a faint bend in the top lip in the last ~100 mm (Kunos's top face narrows where r8 ends; our run-on
    carries it rigidly: up to 2 mm off at the very end); the rib's end is cut by the flare, Kunos has a small bevel;
    the chin's vertical seam (a strip / lower band join).

## Tail / quarter seam (18 Nov, evening)
- Quarter now cut EXACTLY on its clip box too (regress `quarter`: PF_CLIP_EXACT=1), like the tail (x = 0.45) and the
  sill (z = -0.5): seam gap median 2.3 -> 0.3 mm (`D:/ClaudeData/tmp/exact/seamx.py`), quarter 83.6 -> 83.3 % (neutral).
  17 points still 1-4 mm: quarter piece corners that round off 1-3 mm short of the plane (y 0.51, 0.61, 0.74, 0.77).
- FOUND: regress never packed the quarter's build.npz - assemble.py read a stale 17 Nov pack (before PF_NOHATCH);
  regress now packs it. Whole car v4: GEO_body **92.8 / 98.5 %** within 1 / 3 mm (v3 91.0 / 98.6).
  Pictures (local): images/whole_car_v4_grey.png, images/tail_quarter_seam_v1_grey.png.
- LEFT: shading step across the seam on the lower band under the lamps (tail lower band vs the quarter piece:
  tangents differ) + a dark smudge on the tail's lower band = the 'tail lower-band wrap seams' item, next.

## Whole car assembled (18 Nov, 02:30) - plan step 5 started
`python assemble.py CAR regress OUT.npz [OUT.png]` (PICTURE_ONLY=1 redraws): every regress build, left-only parts
mirrored -> `_scratch_research/kn5_study/car_v1.npz` (1.4 M tris). Kunos shell vertices -> nearest of ours, within 1 / 3 mm:
GEO_body 91.8 / 98.8 %, doors L 83.6-93.6 / 97.5-99.3 % (R 89.5 / 94.6: Kunos's right door is not an exact mirror),
bonnet skin 100 %, hood_SUB2 55 % (its underside frame: our underside cap is a simplified stand-in), front bumper
92.2 / 98.2 %, SUB0 98.7 %, SUB1 91.0 %, rear bumper 98.0 / 100 %. Picture: `images/whole_car_v1_grey.png` (Kunos left,
ours right; the door window shows because our door build includes the glass).
v3 (sill + tail with exact box clip): GEO_body 91.0 / 98.6 %, pictures images/whole_car_v3_grey.png + joins_v3_grey.png. v2 (tail clipped to |x| < 0.45, one owner with the quarter): GEO_body 90.9 / 98.6 %, 12 vertices uncovered; pictures
`images/whole_car_v2_grey.png`, `images/joins_v2_grey.png` (rear corner, sill, front corner close-ups).
Found by the close-ups (ownership view: D:/ClaudeData/tmp/bumper/rail_owner.png):
- builds that meet at a clip box edge (tail | quarter at x = 0.45) leave a triangle gap: PF_CLIP keeps whole Kunos
  triangles by their centroid, so each side ends on Kunos's own triangle edges. Fix = clip the triangles EXACTLY at
  the box plane (clip_tris, as the bumper end faces) + a cut plane on every face/strip/grid at the boundary.
- (checked: NOT a z-fight - build_joins.py quarter vs hatch: 2 overlap triangles; the two surfaces sit 1.4-9 mm apart =
  the hatch shut gap seen edge-on.)
- PF_CLIP_EXACT=1 (panel_fit.load_mesh -> clip_box): triangles cut exactly on the clip box. Tried on all four box
  builds (scratch D:/ClaudeData/tmp/exact): sill 98.5 -> 100 %, tail 86.5 -> 90.9 %, quarter neutral (83.3 vs 83.6),
  WING much worse (70.5 -> 54.9: its pieces change and fill_holes trips) -> ON for sill + tail only (regress.sh).
  The quarter side of the tail seam still ends on Kunos's triangle edges (gap smaller, not gone).
- Tried + reverted: a smoothing spline through the front face's rows (against facet chord sag): score 92.2 -> 93.4 %
  but the chin came out lumpy by eye (rows smoothed one by one disagree). Not kept.
NEXT: the clip-box seam (quarter side), then front bumper corner (seam + banding) and tail lower-band wrap seams, hood_SUB2 (55 %: the bonnet
underside frame is a simplified cap).

## Night of 18 Nov: front bumper, sills, tail panel
- **Front bumper** (`bumper_build.py front`, regress step `frontbumper`): skin GEO_frontbumper_SUB2 **92.2 %** of Kunos
  vertices within 1 mm (per-piece baseline 87.1), recess panels + badge (SUB0) 99.7 %, slot inserts (SUB1) 91 %.
  Picture (local): `images/front_bumper_v2_grey.png`. How:
  - bands [0, 1, 13]; Kunos splits one surface into differently numbered pieces along the bumper and draws SOFT piece
    edges along big triangles (r1/r14 on the flat top wandered 30-77 mm, r0/r15 8-31 mm) -> `alias` merges them into
    one band (`pieces()`); bands keep only real creases. The lip r7 is a strip (others), so the sweep reaches the corner.
  - the face band's columns are spaced by HEIGHT (`ycols`), so horizontal feature lines stay on one column (by arc
    length they slid: vertical ripples).
  - section chains are bridged across the plate recess / lower intake (`bridge`, with a direction check and the chord's
    label) and those openings are cut back out of the band face (`holes`, FreeCAD: cutHoles in (u, v), standard mesher).
  - stations stop where the face band shrinks below 85 % (`trim_shrink`): the side flare r5 cuts in there.
  - right-hand pieces that mirror a left one are built as mirrors (all bumpers; r6 was 18 mm off on its own).
  - LEFT: a seam where the sweep meets the corner end face r0eL (wraps ~90 deg, fit p95 2 mm), the flare r5's arch
    edge (36 vertices > 1 mm, max 4.5), SUB1 inserts 91 %.
- **Sills** (regress step `sill`): GEO_body between the quarter clip (z < -0.5) and the wing clip (z > 0.62) under the
  door opening = 3 flat faces + a 4 mm strip, **98.5 %** of area within 1 mm.
- **Tail panel** (new, was not on the list; regress step `tail`): GEO_body behind the hatch - rail over the lamp
  openings, raised plate panel, lower band round the corners. First build per piece: 54.8 % / 86.4 % area within
  1 / 3 mm; small faces 0.1-0.3 mm but the raised plate panel (r0: walls in one piece, max 12 mm) and the wrapped lower
  band (r1 w0-w2, 4-10 mm) want a sweep like the bumpers. THEN: the plate panel swept along x (`bumper_build.py tail`,
  one band, rows oriented top-first) -> tail **89.8 %** of Kunos vertices within 1 mm (per piece 79.8), plate panel
  90.9 %. Sweeping the band under it too made it worse (its lamp-frame end became one poor end face: 38.7 %).
  LEFT: the lower band's wrap-split seams at the corners, a faint fold along the plate panel's lower round.
  Pictures: `images/tail_panel_v1_grey.png` (per piece), `images/tail_panel_v2_grey.png` (swept). (PF_CREASE can't
  be changed with PF_NOHATCH: the hatch ownership lookup asserts its piece sizes.)
- Body coverage: with sill + tail, 92.4 % of GEO_body's vertices are within 1 mm of some build, 21 uncovered (was 344).
- FreeCAD stage: `safe_normal()` everywhere a mesh normal is taken (collapsed strip / sliver tips crashed it twice).

## Rear bumper arch end (18 Nov, night)
- Whole mesh **99.2 %** of Kunos vertices within 1 mm (was 97.9), bands 99.8 % (max 1.13 mm). Picture (local):
  `images/rear_bumper_v3_grey.png`. Full regress: every other part unchanged (bonnet 75.7 -> 77.4 % within 0.3 mm).
- Fixes (general, in the fitters):
  - corner fills that are long slivers (4 pi A / P^2 < 0.3) also try a **ruled face** between their two long sides and
    keep whichever area is nearer Kunos (arch-end r62: Coons 963 mm2 vs Kunos 68 -> ruled 32), and snap 3 mm (not 1.5)
    onto neighbours' edges; left/right fill pairs: right = mirror of left (bumper_build others()).
  - end faces: Kunos's long thin triangles straddle the cut plane and reach 50-77 mm back, so the end region's outline
    folded over itself in the fit plane and the trim cut a false 150 mm slot through r0eL. Now the region is clipped
    3 mm past the plane first (`clip_tris`).
- Left: thin slivers low by r18/r40, the sweep / end-face shading step, groove bottom 0.35-0.7 mm.
- Tools (D:/ClaudeData/tmp/bumper): `idrender.py` (our faces coloured + labelled: finds which face a slit belongs to),
  `ray.py` (what Kunos / ours hit through one pixel), `cmp.py`.
- NEXT: front bumper, then sills.

## Where we are
The car is being rebuilt panel by panel from fitted CAD surfaces (B-spline faces trimmed to their real outlines,
cut exactly on their character lines). It is a **method test** on the Kunos AE86: the curves come from the real
model now; later they will come from photos.

| Panel | State | Area within 1 / 3 mm | Kunos vertices within 1 / 3 mm |
|---|---|---|---|
| Door (80 faces incl. glass, mirror, trims; 23 strips) | done | 88.5 % / 99.7 % | - |
| Front wing (arch lip, sub-panels) | done, small items left | 70.5 % / 96.1 % | 92.5 % / 99.3 % |
| Rear quarter (strips; the C-pillar sweep moved to the hatch) | 17 Nov: built without the hatch's triangles, joins on the hatch build's edges | 83.6 % / 99.5 % (own area) | |
| Roof (crown + rear band + 2 side bands + rear roll) + 7 neighbour strips | 11 Nov (roof_build.py): fair crown, G2 rear roll, strips on its built edges | 65.0 % / 100.0 % | 72.4 % within 0.3 mm, 97.0 % within 1 mm (median 0.13, max 1.2); strips median 0.07-0.27 mm |
| Bonnet (skin, nose, 13 edge strips, corner rounds, underside, nozzles) | done 11 Nov | | skin 100 % within 1 mm, edges 99.2 % |
| Hatch (U sweep + header + deck) | skin built 12 Nov, lower corners 13 Nov (hatch_build.py); corner tab, returns, quarter switch left | | skin median 0.16 mm, 97.5 % within 1 mm (tail 96.5 %) |
| Rear bumper (7-band sweep + end faces + strips/fills) | 18 Nov: arch end closed | | whole 99.2 % within 1 mm, bands 99.8 % |
| Front bumper (3-band sweep, openings cut, SUB0/SUB1 per piece) | 18 Nov night: first full build | | skin 92.2 % within 1 mm, SUB0 99.7 %, SUB1 91 % |
| Sills | 18 Nov night (exact box clip) | 100 % / 100 % | |
| Tail panel | 18 Nov night: plate panel swept, rest per piece, |x| < 0.45 (quarter owns outboard) | | 90.9 % within 1 mm |

The **vertex** score is the honest one: Kunos uses 100-150 mm flat triangles that cut chords across curves, so the
area score marks a correct smooth surface as "off" between vertices.

Pictures (local, not in git): `D:\Claude\_scratch_research\kn5_study\images\` - `door_complete_vs_original_grey.png`,
`wing_v4_zebra.png`, `quarter_v6_foot_sweep_grey.png` (latest quarter: Kunos / before / now, foot close-ups).

## How to run (Nik's PC, everything on D:)
```bash
cd /d/Claude/Claude-/blender/kn5-study
./regress.sh all          # rebuild + score door, wing, quarter, roof (~7 min). Run after EVERY change to the fitters.
```
Reference (2026-11-11 13:00, one owner per surface): **door 88.5 / 99.7, wing 70.5 / 96.1, quarter 85.6 / 99.3** (area within 1 / 3 mm;
the quarter now leaves the roof's triangles out and snaps to the roof's edges);
**roof vertices 72.4 / 97.0 % within 0.3 / 1 mm** (`./regress.sh roof`, 50 s; also prints the neighbour strips).

One panel by hand (the quarter as an example):
```bash
C=D:/SteamLibrary/steamapps/common/assettocorsa/content/cars/ks_toyota_ae86
R=D:/Claude/_scratch_research/kn5_study/blind/quarter_x
export PF_CLIP=0.45,1,0,1.235,-2.2,-0.5                         # the panel's box in AC metres (x, y, z ranges)
python panel_fit.py $C $R GEO_body:w0 'GEO_body:rall!0'         # fit (~30 s)
PF_IN="$(cygpath -w $R)" ./fcrun.sh panel_fit_freecad.py        # CAD faces, STEP, display mesh (~2 min)
python fill_holes.py $C $R GEO_body                              # safety net for real holes
PF_IN="$(cygpath -w $R/fill)" ./fcrun.sh panel_fit_freecad.py && python merge.py $R
python miss_map.py $C $R D:/ClaudeData/tmp/miss.png GEO_body    # misses drawn side/top/rear + area AND vertex scores
python seams.py $R                                               # gaps along joins between our faces
python pack_build.py $R D:/ClaudeData/tmp/build.npz              # one npz for Blender (points, faces, exact normals)
```
Clip boxes: wing `0,1,0,2,0.62,2`; quarter `0.45,1,0,1.235,-2.2,-0.5`.

**Spec syntax** (after the mesh name):
- `:rN` one crease region as one surface; `:rall` / `:rall!0,1` every region (except those listed).
- `:bN` region N split into character-line bands.
- `:archN` region N has a wheel arch whose lip is part of it (front wing).
- `:wN` region N wraps a corner: one cut at 45 deg from its main direction, minor pieces matched to the main one
  and cut on one smooth seam curve (rear quarter).
- `:0,1` connected pieces (glass).

**Switches** (all on by default; `=0` turns off): `PF_LINEMATCH` (bands pinned to their shared lines), `PF_WMATCH`
and `PF_SEAM` (wrap sub-panels), `PF_BLEND` (rolls built from their neighbour), `PF_RE` (FreeCAD approxSurface
fallback), `FH_CHORD` (hole filler ignores Kunos chord sag). `PF_WRAP` = wrap cut angle (45).

**Blender** (blender-mcp; standing approval, load the blender-* skills; never reset the world):
- Collection `AE86_quarter`: `quarter_orig` (Kunos, its own normals), `quarter_fit_*` builds, `orig_regions` and
  `m_faces` (faces in random colours, for finding which face is which), lights `LGT-q_*`, camera `cmp_cam`.
  Other collections are excluded from the view layer; `AE86_door_full` and `AE86_wing` hold the door and wing.
- Load a packed build: npz -> `me.from_pydata` with AC (x, y, z) -> Blender (x, -z, y), smooth shading, custom
  normals from `N`, material `grey_clay`. Render ours and Kunos with the same camera, one hidden at a time, and
  put them side by side with PIL outside Blender (Blender's Python has no PIL).

**FreeCAD:** only through `fcrun.sh` (D: paths, CurvesWB in `D:\ClaudeData\FreeCAD\Mod`). Live FreeCAD MCP:
`fc_call.sh TOOL JSON` (http://127.0.0.1:3000/mcp).

## Next (in order)

### 0. C-pillar foot - DONE 11 Nov (sweep_build.py); small join items left
The foot is NOT a 3-way vertex blend: it is a flat deck + one wrapped skirt (side -> broad plan corner -> rear face)
joined by one tight roll that continues the pillar's shoulder. So the pillar's stations carry on past its end, marched
along the roll's spine (steered on the virtual sharp corner X, normal kept parallel to the deck) round the corner and
across the rear: 32 pillar + 22 foot stations, ONE grid surface (no pillar/foot join). Foot profile = top line (last
60 mm) + G2 blend + side curve c3 u^3 + c4 u^4; blend ends by a model search, pass 2 near smoothed setbacks; raw rows
smoothed column by column. The deck interior = face `r1d0` (fit to its own vertices + the sweep's top rows, cut on the
sweep's top edge by a band poly). `PF_PILLAR_FOOT=0` restores the old pillar + `r1x10` foot face.
Lessons (paid for): smoothing profile PARAMETERS separately broke their coupling (rows 7.7 mm off); smoothing the
setbacks hard can't follow the real 30 -> 3 mm change at the corner (77 %); FreeCAD `approximate` failed QUIETLY on the
54 x 32 grid (6 poles, 17 mm off) - the grid face now falls back to `interpolate` when approximate misses by > 0.5 mm.
Touch-ups done (11 Nov, `images/quarter_v7_foot_touchups_grey.png` / `_close.png`):
- corner pinch + pinhole: the blend's ends jittered between stations and columns tied to them slid along the surface
  (18 mm kinks, the interpolated grid pinched) -> every station is resampled at fixed arc distances from its anchor
  (the point nearest the virtual corner X) before the column smoothing (`PF_SWEEP_RESAMPLE`, default on);
- cracks on the deck join: the deck is cut on the grid face's REAL top edge (`cut_grid_edge` in the FreeCAD stage; a
  polyline through the stations cut chords, ~0.5 mm short round the corner); the prism may only SPLIT the face, so the
  deck-side pieces are kept by their centre of mass; the deck outline reaches 20 mm past the edge so the cut makes it;
- the pillar-base notch: the deck gets the sweep's flat top band (E0 + 0/8/16/24 mm) as tangent data - lumps gone.
  (A constant top arm put a hump over the window edge: reverted.)
Left: two faint hairlines on the deck join (sewing will close them), a thin dark sliver along the drip-rail edge near
the notch - check when the roof is built.

### 0b. C-pillar r1 - pillar part (11 Nov morning, kept as the first 32 stations)
Research: `blender/research/reports/Smooth region segmentation into faces.md` (12-step pipeline). Built
(`blend_build.py`, spec `GEO_body:pillar1`, in regress.sh):
- Sections square to r1's main axis; on 'pillar-like' stations (total turn 40-85 deg, < 110 mm wide) the designer
  profile = top LINE + G2 quintic shoulder blend + side LINE. A / D (blend ends) = where the signed cumulative turn
  passes 5 % / 95 %; the blend is fitted only to the TURN points (they lie on Kunos row edges = on the surface; points
  on diagonal edges are chords). The profile's defining data (edge points, A, D, blend tensions) is smoothed along the
  length, then every profile rebuilt; FreeCAD `approximate` through the grid (tol 0.02 mm).
- Stretch s -645..+135 mm (PF_PILLAR_S): 32 stations; top 34 mm, shoulder chord 22 mm turning 63 deg, side <= 21 mm;
  the shoulder widens to 37 mm at the foot. Pillar vertices p50 0.17, p95 0.50, max 0.73 mm (was p95 2.4 mm).
- Ends (roof junction `r1x00`, foot `r1x10`) = ordinary faces with the pillar's 3 end station rows as extra data
  (PF_PILLAR_JOIN) and an exact plane cut (`cut_planes`, new in the FreeCAD stage) at the end stations.
- Quarter 79.4 / 96.9 -> **84.4 / 99.5 %** area within 1 / 3 mm (vertices 88.3 / 98.6 %). Grey:
  `images/quarter_v5_pillar_grey.png`, sections `images/cpillar_sections_v5.png`.
Left:
- **Foot (r1x10)** = the whole tail-top corner (deck wrapping ~90 deg into the rear panel), one height field, p95
  2.4 mm; join to the pillar 0.5 mm median / 2.7 mm p95, visible as a soft line. MakeFilling on its Kunos outline
  failed (10 edges incl. clip teeth; `BRep_API: command not done` with points). Next try: split it like the pillar
  (deck top line + corner blend + rear face, stations along the car's x axis) or `:w` corner split, with the pillar's
  end rows as data; then a small G1 fill only where the shoulder dies out.
- Roof end (r1x00): faint line at the join (0.36 / 1.15 mm) - judge again once the roof is built.
- Flat-facet samples (corner normals within theta_max = 8 tau / L, tau 0.3 mm) as data in fit_panel / fit_bands:
  tested, not yet switched on.

### 1. Thin strips - DONE 10 Nov late (`strip_build.py`, see PANEL_FIT_TECHNIQUE.md "Thin strips")
Narrow crease faces are ruled surfaces on shared side curves; a side on a wide face is that face's own built edge.
Lamp-top channel (r17 / r13 / r14 / r18) now matches Kunos in grey (`images/lamptop_strips_vs_kunos_grey.png`).
Left to do:
- **Multi-neighbour sides:** a long side made of runs along several faces (rear quarter r7, the 1.4 m drip rail: r1,
  r4, r21) needs a chain of curves (rail = wire, `makeRuledSurface` on wires). r7 stays an ordinary face meanwhile.
- **Wide faces trimmed on strip-strip curves:** today a strip takes the wide face's edge as it is (0.5-1 mm from the
  Kunos crease); the next step is to fit that edge once from the Kunos crease and trim the wide face on it (2D curve
  in its parameter space, `toShape(surface)`, the same edge object in both faces, as the research recommends).
- `seams.py` reads a narrow strip's far edge as a join (p95 ~4 mm on strips under 5 mm wide): measure joins only on
  boundary vertices whose nearest face is the strip's recorded neighbour.

### 2. Rear quarter leftovers
- A hairline down the vertical edge beside the lamp opening (the r27 return).
- A small notch at the sill below the B-pillar.
- The kink where the C-pillar meets the roof rail (clip edge at y 1.235): judge it once the roof is built.

### 3. Front wing leftovers
- Like-for-like zebra (both as exact smooth surfaces) to judge swirls on the wing top and the lip's front end.
- The small roll behind the arch (rear:b1, 38 vertices, 5.9 mm), fragments at the bottom-rear corner.

### 3b. Roof - first build 11 Nov (`roof_build.py`, `roof_score.py`)
Run: `./regress.sh roof` (30 s), or by hand `python roof_build.py $C $R && PF_IN="$(cygpath -w $R)" ./fcrun.sh panel_fit_freecad.py && python pack_build.py $R X.npz &&
python roof_score.py $C X.npz`. Pictures: `images/roof_v2_rear_roll_grey.png` (Kunos / crisp line / roll), `images/roof_v1_grey.png`; crown isophotes `images/roof_crown_isophotes.png`.
Grey Kunos/before/now: `python D:/ClaudeData/tmp/roof/grey3.py BEFORE.npz NOW.npz OUT.png` (uses `view.py` there).
What the Kunos roof region (GEO_body, 422 tris, exactly symmetric, full width) really is:
- **crown** from the rear line (z ~ -0.896) to the windscreen header; the front rolls down progressively (no line);
- **rear band**: a flat ~16 deg strip behind a crisp-ish line (~10 deg turn in one row) down to the rear edge;
- **side bands** (rear half only, z < -0.517): ~20 deg strips outside the side line (x ~ 0.461, Kunos holding loops at
  0.457 / 0.466), out to the C-pillar shoulder; in front of z -0.517 the drip strip (own Kunos region) takes over.
How it is built: every face is a B-spline over the PLAN (frame s = z, t = x, h = y) so shared trim curves are the same 2D
curve in both faces; bands are fitted to their vertices + the crown / each other along the shared edges (G0 rows,
seams 0.003-0.03 mm). The crown is ONE surface mapped to its edges: s' = 1000 (z - zr(x)) / (zf(x) - zr(x)) (rear line /
front edge as even quartics, so the map is exact in the x basis), single span degree 7 along x degree 5 across, knots at
s' 500 / 850, mirror-paired poles; trim curves converted to (s', x) (1-4 um). FreeCAD stage now reads `du` / `dv`.
Lessons (paid for, all with isophote maps - `iso()` stripes of n.L, islands = waviness):
- Kunos roof VERTEX HEIGHTS are lumpy at 0.3-0.7 mm, but its vertex NORMALS are fair. A plan-grid crown fitted to the
  vertices (9x14 cubic, 0.09-0.14 mm RMS) ripples visibly in grey; third-derivative fairing only clears it at lambda 1e7
  (1 mm RMS, 3 mm max). Normals as slope data are inconsistent with the heights (p95 20-30 deg near the edges where
  Kunos averages across creases; interior ok) and do not fix it either.
- The centreline row sits ~1.1 mm HIGH against every smooth symmetric crown: Kunos's half-model leaves a slight ridge
  at x = 0 (row slopes 1.5 deg at once beside the centreline, 2.4 deg further out). Our fair crown ignores it - by
  design (the real roof and Kunos's own normals are smooth there).
- Leaving the holding loops out of the crown data made the side bulge WORSE (9.7 mm): kept in (RF_HOLD=0).
- Fair crown + chords: the facet distance in the 313-459 mm side strip is real chord sag (~1.3 mm predicted), not error.
**Rear roll - DONE 11 Nov midday** (`rear_roll` in roof_build.py, `RF_ROLL=0` = old crisp line):
- Kunos rows across the line (x 0): z -833 / -871 / -896 / -917 / -942, facet slopes 2.0 / 5.5 / 15.7 / 16.1 deg; the
  vertex normals are plain averages of those facets, so AC shades the 10 deg turn as a soft roll from row -871 to -917.
  The side line (holding loops x 457 / 466 round 461.5) runs straight on through the rear band to the rear edge: the
  two lines simply cross.
- Rear line R(x) = even quartic through the old crown/rear and side/rear edges (0.27 mm). Roll from zB = R - 21 (rear
  band) to zA = R + 25 (crown; side band outside the side line) = `RF_ROLL_A` / `RF_ROLL_B`. Parameters (u, x), u =
  z - zB: z linear in u, quartic in x -> exact. Height = QUINTIC Hermite in u matching value, d/dz, d2/dz2 of both
  neighbours at constant x -> G2 on both edges by construction (checked: G0 0 um, normals <= 0.0002 deg; 0.05 deg in
  the last 1.5 mm at the ends). One span deg 5 across, deg 5 along with the rear band's x knots as TRIPLE knots (its
  jets are only C2 there; without them 0.08 deg); a knot 1.5 mm from an end made huge end poles - dropped.
- Split at the side line x = +-461.5 (where it meets zA): centre piece (front = crown, untrimmed natural edges) +
  two corner pieces (front = side band, outer end trimmed on the roof outline in (u, x)). Pieces meet within 5 um;
  the side line's crease fades out across the roll to nothing at the rear band.
- Neighbours cut back with plan polygons on the exact edges (`cut_polys`, 10 mm segments: 1 mm segments made the crown
  mesh 124k tris / 8 min; now 30k / 22 s; the FreeCAD stage takes a per-face `maxlen`, crown 12 mm).
- Joins on the built meshes: roll to crown / rear band 1-6 um (p95 5 um); corner pieces 0.06-0.12 mm = display-mesh
  chord sag on the tight side-band curvature (the surfaces meet exactly).
- Scores: vertices 67.2 -> 67.9 % within 0.3 mm, 97.0 % within 1 mm, max 1.2 mm unchanged (the roll sits up to ~0.9 mm
  under the old corner vertex row at z -896, as a real radius must).
- White specks in grey renders: NOT pinholes (every face's open edges form one loop = its outline); z-buffer raster misses.
Left (in order):
1. Nik (11 Nov): the roll "looks ok"; he will judge it properly later, with the complete car. Keep RF_ROLL_A / _B
   (25 / 21 mm) until then; narrower = sharper. Don't spend more time on it now.
2. Neighbours - DONE 11 Nov 12:00 (`neighbour_strips` in roof_build.py, `RF_STRIPS=0` = off). Every roof neighbour in
   Kunos is a thin return 2-4 mm wide (crease pieces of GEO_body above y 1.0; piece 0 = roof): windscreen header r11,
   drip strips r12/r13, rear header strips r9 (on the roof) + r10 (on r9 and the hatch surround r1), corners r18/r19.
   Built by strip_build: the roof side's nb_name is the prefix 'roof:' (every roof face), so its rail IS the roof's
   built edge (0.02 mm); strips are named 'roofnb:rN'; a side on a region not built here = Kunos vertices.
   Kunos strip vertices -> ours (median / max): r9 0.11, r10 0.18, r11 0.17/0.42, r12/r13 0.07/0.38, r18/r19 0.27/1.10.
   Fixes on the way: the roof outline sides are now fitted to the polyline resampled every 5 mm (fitted to vertices
   50 mm apart they wiggled +-2 mm and the drip strip could not use the edge; roof vertices 67.9 -> 72.4 % within
   0.3 mm); `face_edge_points` keeps, where two built edges run side by side, only the one nearer the Kunos side
   (crown outline vs side-line edge at the drip strip's rear end); `regress.sh all` unsets PF_CLIP before the roof
   (the quarter's clip box broke the roof step). Picture `images/roof_v3_neighbour_strips_grey.png`.
   **C-pillar-top corners - DONE 11 Nov 13:00** (picture `images/roof_v4_cpillar_corners_grey.png`):
   - Rear header strips r9/r10 wrap ~30 mm down round each rear roof corner: built as CHAIN strips now (strip_build
     prefers the chain version when its spine is > 3 % longer; strips under 5 mm may turn 30 deg per 20 mm, wider
     ones 20). r9/r10 Kunos vertices max 20 -> 1.27 mm.
   - **One owner per surface:** the quarter build used to remake the roof's edge (a side-band sliver, the header
     strip ends, the drip-end corner) -> two overlapping surfaces, blotches in grey. `PF_NOROOF=1` makes
     `load_mesh` leave out every triangle the roof build owns (`roof_build.roof_owned`: roof + its neighbour strips);
     quarter clip y now 1.3 (the 1.235 clip orphaned 4 C-pillar-top triangles = the white line across the pillar top).
   - **The roof is the master** (`PF_MASTER` = its packed build): in `fit_panel`, a piece's outline loop that runs
     within 2.5 mm of the master's open boundary is densified (2 mm) and moved onto it, and those points are fit
     data (x3). Window-surround panel (quarter r4) <-> roof: gap median 0.32 -> 0.04 mm. regress.sh builds the roof
     FIRST, then the quarter. Quarter 85.8 -> 85.6 % (r4 fit p95 0.29 -> 0.54 mm: it now passes through the
     roof's edge, incl. the vertex-fitted wrap ends).
   - Tried and dropped: the roof's strips taking the QUARTER's built pillar edges (`PF_FOREIGN`, per-face BREPs in
     `<build>/faces/` - the mechanism stays): it fed the old quarter edge error round in a circle. Masters first.
   - Left (small): r18/r19 corner strips and the wrap ends use Kunos vertices for their pillar side (0.6-0.8 mm);
     Kunos shades its 2-4 mm returns as soft rolls (bent normals), ours are crisp (exact normals) - judge on the
     complete car.
3. The side line itself is a ~9 mm roll in Kunos (holding loops 457 / 466) and still a crease in ours - same quintic
   roll machinery along x if Nik wants it softer.

### 3c. Bonnet - first build 11 Nov (`bonnet_build.py`)
- Kunos skin = GEO_hood_SUB1 crease region 0 (1274 tris, mirror-exact). C (raised centre, full width, sym poles, deg 5,
  z knots 880/960/1040/1250/1450/1650, x knots +-150/300/400/470, lam 10): vertices rms 0.30, max 0.71 mm = Kunos's own
  +-0.6 mm lengthwise washboard (rows alternate at 100 mm; our fair C ignores it, by design). O (outer, right fitted,
  left mirrored, deg 5 x 3, single span across): rms 0.21 mm (the washboard reaches its rows near the line).
- Step line: fair plan spline through the measured mid-row points, tail tip (440.9, 885.2) -> hook (R ~44) -> notch
  corner (361.5, 1721), 914 mm; left side = C all along (rearward on the tail). Band = quintic Hermite across from C's
  jets at A and O's at B (width 8 mm at the tip, 16 through the hook, 20 on the rear main run, 10 at the notch),
  55 poles along incl. 9 triple-knot crossings of C / O knot lines; Hermite fit 1 um.
- The tail dies by height: C fitted with G2 rows = O along the seam S (the band's end cross-section carried on
  rearward): value 0.6 um, slopes 1e-4. Behind the tip (s < 0) everything is O (= C there).
- Classification lessons: the outer panel's FRONT edge vertices (lamp bays, x >= 366, z < 1730) must be O data, or O
  dives 9 mm at the notch; the rear zone behind the hook needs C knots at x +-400/470 (else 1.8 mm misses there).
- FreeCAD: all bonnet faces use the outline-prism cut (own_plane) + cut_polys; cut polygons thinned to ~5 mm segments
  (4000-point polygons hung OCC for 13 min). Build 2 min.
- Score (Kunos vertices, no nose): median 0.13, p95 0.55, max 1.27 mm, 99.6 % within 1 mm; band rows max 0.69 mm.
  Picture `images/bonnet_v1_panels_step_grey.png`. Visible: tiny gap/dip at the notch corner where band, C and O end.

**Nose - DONE 11 Nov pm** (`front_face` + `nose_roll` in bonnet_build.py; `BN_NOSE=0` = old build; picture
`images/bonnet_v2_nose_roll_grey.png`, roll choice `images/bonnet_v2_nose_A_vs_B_grey.png`):
- Kunos nose = one section swept across x: rows at the same heights in every column (front-face rows y 655.40 / 639.27
  everywhere), shifted in z by the bowed plan front edge e(x) (6.3 mm over +-348; even quartic in x, 0.28 mm = Kunos chords).
- Front face F: h = a(x) + b(x) (z - e(x)), fitted to the face rows (z > e - 26): slope -52.53 deg, rms 0.25 mm. B-spline
  degree 1 x 5 (exactly straight along z).
- Roll: parameters (u, x), z = e(x) - A + u, W = A - B constant -> exact in x. A QUINTIC G2 Hermite could not do it: Kunos's
  roll is progressive (only 6 deg turn over z 1770-1855, then 31 deg in the last 27 mm), so a quintic sat 4-5 mm high, or
  (roll starting late) C did the bending (R 28 mm). Now DEGREE 7: c0-c2 from C's jets, c5-c7 from F's (G2 by
  construction; checked on the poles: G0 0.3 um, slopes equal, d2h/dz2 diff 5e-8 /mm), c3 / c4 = straight split + ONE
  fitted offset each for the whole width (x-dependent offsets overfitted: +-12 mm swings).
- A / B chosen by eye: best vertex fit A 68 / B 20 (rms 0.24, R_min 43 mm) showed a dark band in grey; A 72 / B 16
  (R_min 68 mm, research target 70-110) reads like Kunos -> default (`BN_NOSE_A` / `BN_NOSE_B`). No inflection.
- C now takes tongue data up to the roll start (z < e - A + 1) and its domain runs to z 1900 (its jets at the roll start).
  C max 0.71 -> 0.84 mm (the new tongue rows), band-edge slope miss 0.85 -> 1.07 deg.
- Scores: nose 135 vertices median 0.17, p95 0.46, max 0.76 mm, 100 % within 1 mm; all 695 skin vertices median 0.13,
  99.7 % within 1 mm. The 0.9 mm tip facet (-62.4 deg) is left to the nose chamfer strip (step 11).
- Lesson: cut polygons with 10 mm segments across the centre face made Mefisto mesh it 4x finer (99k tris, 4 min); 42 mm
  segments (chord sag 0.02 mm) -> 25k / 34 s. panel_fit_freecad.py now says when Mefisto fails and falls back.

**Edges - DONE 11 Nov evening** (`edge_strips` in bonnet_build.py, `BN_STRIPS=0` = skin only; picture
`images/bonnet_v3_edges_grey.png`; build 3.5 min):
- Every Kunos edge crease region of GEO_hood_SUB1 is a ruled strip (strip_build): side chamfers r9/r10 (1.2 mm) -> side
  returns r2/r3 (13.6 mm); nose chamfer r11 -> lip r4 (7.3 mm); notch chamfers r12/r13 (1.3 mm, CHAIN round the R 9.3
  notch corner) -> lamp-bay walls r5/r6 + tongue walls r7/r8; rear flange r1 (15.7 mm straight wall). Skin side = the
  skin's built edge ('hood:' prefix, 0.01-0.12 mm); strip-strip curves shared.
- strip_build options (default off, the bonnet turns them on): `corner_free_w` (chains narrower than this skip the
  sharp-corner check: the 1.3 mm notch chamfer turns 90 deg), `ruled_inside` (a region with inside vertices that are within
  `SA_TOL` 0.3 mm of the rulings is a plain strip: the flange's holding rows), `vctrl_mm` per strip (Kunos-vertex rail
  control spacing; 4 mm on the notch chamfers: their wall-side rail was 1.9 mm off round the corner, now 0.28).
  `SB_PAR_MAX` (parallel-rulings exemption) exists but is off: merging corner patches into walls lost the corners.
- Corner fills (new FreeCAD stage, `corner_fill` entries): the Kunos corner patch outline (1 mm) is snapped onto the
  nearest built edge (1.5 mm); its SIDES are the snap runs. Two long runs on two strips (wall ends) -> **G1 round**: cubic
  Hermite sections leaving each wall along its own surface (arc handle length), lofted (r14-r21: front outer corners,
  notch corners, rear corners, nose corners - they now read rounded like Kunos's averaged normals). Otherwise a Coons
  patch on the 4 runs (r22-r25). `makeFilledFace` ballooned 10-14 mm off - never use it here; Part.makeFilling does
  not exist in FreeCAD 1.1.
- Notch skin gap fixed: C's cut at the band's notch end now follows the band's slanted end edge (a wedge was uncovered).
- `pack_build.py` bug fixed: normals were looked up by name PREFIX ('hoodnb:r1' took 'hoodnb:r10' -> zeros -> black
  flange). Exact name first now; any earlier build with r1/r10-style names may have had zero normals on some faces.
- Scores: skin 695 vertices median 0.13, 100 % within 1 mm; edges (526 Kunos vertices r1-r13) median 0.06, p95 0.50,
  max 1.2 mm, 99.2 % within 1 mm (the rounds sit up to ~1.2 mm off Kunos's flat corner triangles).
- Left: pin-holes ~1-2 mm on top of each round (round top vs chamfer ends + skin corner) -> sew step; the rounds' outline
  is 1.8-2.8 mm off Kunos's chord outline by design (a real radius); seams.py still reads narrow strips' far edges as joins.

**Steps 13-14 - DONE 11 Nov night** (picture `images/bonnet_v5_complete_grey.png`; `./regress.sh bonnet` 3.8 min):
- OCC sewing (`sew_build.py`, kept for later) REFUSES the boolean-cut skin faces (centre, outer L/R, bands) even at 1 mm,
  though the joins measure 0.02 mm; strips, corner fills and nose faces do sew. Part::Sewing is not available headless;
  ShapeFix / rebuilding did not help. Not solved - the watertight check is done on the meshes instead:
- `mesh_holes.py BUILD.npz 0.3 [--fill OUT]`: a face's boundary edge is free when > 0.3 mm from every other face; free
  edges chained into groups. Found a real defect: C kept a FLAP over O along the lamp-bay front edge (two owners) -> polyO
  now runs forward along x = B-end ahead of the band. Left: 8 pin-holes (2-10 mm, corner meetings) -> fan patches
  ('holefill:k', mesh only). Remaining free = the real open bottoms (flange+returns 3.3 m, lip, walls) + 4 bits <= 2 mm.
- `clearance.py`: vs every Kunos mesh within 40 mm (GEO_body, headlights, details, wipers, side lights): closest approach
  ours = Kunos's (body 1.01 / 0.98, headlights 0.02 / 0.01, details 0.14 / 0.14 mm); 'behind our surface' counts equal
  Kunos's own under the same test (shared seats); side gap at z 1650 2.71 vs 2.62 mm.
- `underside_build.py`: cap from OUR free bottom loop (chained, 10 mm resample) -> rim 10 mm inside / 10 mm under the
  skin -> lid on a 120 mm plan grid 25 mm under the skin (Delaunay, inside the rim). 1623 tris, never above the skin,
  Kunos SUB2 vertices median 0.9 / p95 5.3 mm. Washer nozzles (Kunos SUB0 measured per z: 18.6 x 11.5 mm to z 963, then a
  quarter-ellipse to 8.4 mm at a blunt front): superellipse loft, own-vertex end caps; Kunos vertices median 0.48 / max 1.2.
- Left (for the AC-ready stage): the notch pin-hole fan shades dark; the lid shows faint facets; nozzle front face crisper
  than Kunos's; B-rep sewing of the skin faces.

### 4. Rest of the body, panel by panel
**Roof research done:** `blender/research/reports/Roof surfacing.md` (16-step build table). Key points: roof = master
surface, one full-width face overshooting 20-40 mm, degree 5 single span vs cubic by cross-validation; fit VERTICES only
(roof facets are chords: the 4 deg flat-facet rule would wrongly feed sagged samples - use 8 tau / L ~ 0.9 deg);
third-derivative fairing, not thin-plate (it flattens the crown); score vertex RMS + signed crown bias, not area within
1 mm; own numpy least squares with G1/G2 rows (MakeFilling can't do G2); trim with `Part.Face(srf, wire)`; then refit
r1x00 and the drip strips from the roof's own edge.
Order: **roof** -> bonnet -> hatch -> front and rear bumpers -> sills. Kunos keeps the shell as one mesh (`GEO_body`)
with doors, bonnet, hatch and bumpers separate; we follow that split, pick each panel out with a clip box, then the
crease / band / wrap machinery. Rules that already hold:
- Corner wraps: `:wN` (one cut, matched seam). Arches: `:archN` when the lip is inside the region; when Kunos made the
  lip its own crease faces (rear quarter), plain bands + `:rall` do it.
- Fit every small face (`:rall`); the hole filler is a safety net only.

### 5. Assemble and check the whole car
Mirror the left half to the right; exact scores against the full skin; zebra and grey from all sides; one final
picture per finished section.

### 6. Make it AC-ready
Quad display mesh per face (~20 mm grid, 20-35k tris on the paint, loops along the lines, exact normals); unfolded
skin UV, baked AO, LODs, standard dummy names, two-layer glass.

### 7. Afterwards
Lamps, grille, badges; interior survey; then **from photos** (Nova first: it has solved cameras and traced windows):
trace outlines and character lines, run the same fit/trim/cut, check by eye. Parked: steward app, Nova grading.

## What happened on 17 Nov
- Quarter without the hatch (`PF_NOHATCH`): new spec, `PF_HATCH_BUILD` (wide-face outline points shared with the hatch
  snap onto the hatch build: `master_snap(path=, only=)`) and foreign strip sides (`nb_name = 'hatch/'`, faces loaded by
  `PF_FOREIGN=hatch=<hatch>/faces`). Cross-build check: `build_joins.py A B` (open edges of A near
  B with their gaps, A triangles lying on B). Picture `D:/ClaudeData/tmp/quarter2/qh_new.png` (quarter + hatch + roof).

## What happened on 13 Nov (morning)
- Hatch lower corners: our corner sat 1-3 mm inside Kunos (sections through the fan's flat facets) and creased in grey (an
  S-fold in the plan heading behind the wrap). Fixed by: spine faired (mu 1e-3, `HT_SPINE_*`), rows smoothed along the
  spine in local frames (`smooth_rows_local`, `HT_LOCAL=1`), corner-zone local smoothing with pinned row ends
  (`zone_smooth`, `HT_CS_*`), corner-zone vertex offset field (`refine_to_vertices(zone=...)`, `HT_CORNER=1`, `HT_CR_*`).
- Dropped: PN-triangle sections / PN lift of section points (Kunos normals inconsistent), explicit fan-row walking.
- Pictures (local): `D:/ClaudeData/tmp/hatch2/mu_corner.png` (corner close-ups), `mu_full.png`.

## What happened on 12 Nov (morning)
- Hatch measured: part of GEO_body (piece 2, 1270 tris), exactly symmetric; the quarter's 'C-pillar' was its side band.
- `hatch_build.py`: U sweep = sweep_build's pillar stations (unchanged) + the foot march run on to x = 0 over the whole
  skin (`Fm`), then: pass 2 re-cut square to a smooth spine (the march's own planes swung +-0.3 rad round the corner);
  rows anchored at the 15 deg turn point (the old anchor / blend ends jittered 2-24 mm); top arm 25 mm (deck is its own
  face); rows end ON a fair outer-edge curve (scalloped skirt edge before); one symmetric smoothing spline along the spine
  (30 mm knots); mirrored; FreeCAD `approximate` deg 5 (dev 0.001 mm) with a STRUCTURED mesh from the grid's (u, v)
  (5 min of srf.parameter() normals -> 20 s).
- `sweep_build`: `SIDE_C2` = skirt curve with curvature at D (u^2 term) and the quintic blend made G2 to it
  (w = 2.5 c2 b^2 on the 4th control point): side rms 0.6-0.8 -> 0.15-0.45 mm. `edge_cos` (steep-edge filter) kept as an
  option, off: it starved the corner sections.
- `panel_fit_freecad`: deck cut polygon thinned by Douglas-Peucker (0.02 mm): 155k triangles / 19 min -> 10-40k / 10-80 s.
- Tried and dropped: vertex refinement of the grid (offset field on Kunos vertices, `HT_REFINE=1`): vertices median 0.10
  but ridges along the knee and pillars in grey (index-space bicubic vs the real surface, field too free).
- Pictures (local): `D:/ClaudeData/tmp/hatch/hatch_v3_grey.png`, `v3_botcorner.png`, `wire_corner_b.png` (Kunos fan).

## What happened on 11 Nov (night)
- Bonnet complete: mesh watertight check (C flap over O fixed, 8 pin-holes filled), clearance = Kunos, underside cap, nozzles.

## What happened on 11 Nov (evening)
- Bonnet edges: 13 edge strips, 12 corner fills (G1 rounds on wall corners), notch skin gap, pack_build normals bug.

## What happened on 11 Nov (afternoon, late)
- Bonnet nose: straight front face + degree-7 G2 roll (shape chosen by eye, R_min 68 mm); bonnet build 2.5 min.

## What happened on 11 Nov (13:00)
- C-pillar-top corners: header strips wrap the corners (chain strips), one owner per surface (PF_NOROOF), the roof as
  master for the quarter (PF_MASTER, roof built first), quarter clip y 1.3; regress.sh clip leaks fixed.

## What happened on 11 Nov (noon)
- Roof neighbour strips (7 per car) built on the roof's own edges; roof outline resampling; edge sampler picks the
  nearer of two parallel edges; regress.sh PF_CLIP fix. Door / wing / quarter unchanged (88.5 / 70.5 / 85.8).

## What happened on 11 Nov (midday)
- Roof rear line rebuilt as an exact G2 quintic roll (3 faces), neighbours cut back on its edges; roof added to
  regress.sh; roof build 9 min -> 30 s. Picture `images/roof_v2_rear_roll_grey.png`.

## What happened on 11 Nov (night)
- Chain sides (drip rail r7, door SUB1 r12/r14), fold flanges (C-pillar window flange r6 as two strips), sanity checks
  incl. the sharp-corner rule (door SUB0 r4 stays a face). Commit 7b29ae3.
- Blender was not running: grey pictures made with `grey_render.py` (numpy z-buffer,
  smooth shading, same ortho camera for Kunos and ours).
- Found the C-pillar "tube" (Next 0).

## What happened on 10 Nov late (thin strips)
- Deep research (3 threads + report) on narrow strips between panels; report in `blender/research/reports/`.
- `strip_build.py` + FreeCAD stage: 14 strips on the quarter, 21 on the door, 5 on the wing; door 87.9 -> 88.4 %.
- Triangle winding now follows the exact normals for every face (fixes dark ruled faces).

## What happened on 10 Nov (short log)
Full detail is in git history and `ACHIEVEMENTS_REPORT.md` section 7.
- **Door finished:** crease strip (missing 5 mm ledge face; chamfer found with short section arms), window frame
  ring, beltline roll built as a true blend from the skin (tangent by construction), joins measured (`seams.py`),
  5 mm shut-line returns, every small face (`:rall`, wrap split > 70 deg). 80 faces.
- **Front wing:** wing picked out of the shell with a clip box; arch found automatically (R 354 mm); the lip follows
  the whole opening edge as a rail and stops where the flare stops; sub-panels at the arch (above / behind / in
  front) so character lines run edge to edge; ledges seen edge-on become step cut lines; FreeCAD approxSurface
  fallback; `regress.sh`; Class-A rule (fairest surface within tolerance).
- **Rear quarter (night):**
  - the side wraps round the rear corner into the strip under the lamp: `:wN` cuts once at 45 deg (k-means on
    normals sliced the tumblehome side into strips and lost its lines - don't);
  - the minor piece is fitted after the side with samples of the side's finished surfaces as data beside the seam,
    and both are cut on ONE smooth seam curve fitted halfway between them (no zig-zag teeth, no crack);
  - **line pinning** (all panels): neighbouring bands averaged and refitted on their shared line - joins 0.3-2.3 mm
    median -> 0.1-0.4 mm; it also lifted the door 87.6 -> 87.9 %;
  - **hole filler fixed:** it was laying bad second patches over correct faces where Kunos's flat triangles sag off
    the curve (the "fold" over the C-pillar corner). A far triangle is chord sag, not a hole, when a face lies over it
    along its normal and its three corners sit within 1.5 mm of our faces;
  - the C-pillar (r1) stays ONE surface: the 45 deg split runs along the whole pillar, and approxSurface gained nothing.
- New tools: `miss_map.py`, `pack_build.py`; FreeCAD step takes `cut_polys` (several cut areas per face).

## Rules Nik has set (keep)
- **Drives:** everything runs on **D:**; nothing uses C: (temp files in `D:\ClaudeData\tmp`).
- **Communication:** short messages; at the end of each turn, say what was done and show one picture; judge matches
  by eye (grey side by side with the original, same camera).
- **No smoothing "fixes".** Build crisp surfaces from curves.
- **Saving:** commit and push to the Claude- repo after each step; the public copy updates itself.
- **Assets:** never commit game assets or renders of them (kn5, textures, `images/` stay local).
- **Blender work:** load the blender-* skills and use the blender-mcp tools (standing approval).
- **Research first:** run the deep-research skill on how a new kind of problem is properly solved before tackling it
  (the wing's arch research is in `blender/research/reports/`).

### Rear bumper touch-ups (17 Nov evening)
- Tiny crease pieces (1-3 tris, 88 of them at the arch-end folds) grouped by shared edge + facing -> 22 corner fills. Whole mesh 96.3 -> 97.6 % within 1 mm.
- Inner lip: strip_build chain strips on a U took the far corner as an end ("farthest apart") -> r17 ended mid-corner, r5 cut the corner at 2x area. Now the second end = halfway round the outline when the sides come out unequal (strips > 0.5 m only; no other panel's strips change). r5 median 3 -> 0.03 mm. Whole 97.9 %.
- Groove ends r20/r21: corner fills clipped on the last-station plane, right = mirror, dense Coons sides (`dense`). Meets the end face exactly; groove bottom between the two fills still 0.35-0.7 mm.
- Picture: images/rear_bumper_v2_grey.png. Close-up at the arch end shows REAL slits left: between the arch-edge return strips and the end face r0eL (white wedges, row 3 of the picture), plus a dark seam line along the lip. NEXT: those arch-end slits (ourholes.py-style check: our open edges where Kunos is closed, D:/ClaudeData/tmp/bumper/ourholes.py), then front bumper, then sills.
- Long runs: always `timeout` + a Monitor watchdog (a FreeCAD run hung 15 min on a MEFISTO mesher failure unnoticed).

## 25 Nov evening
- Tail plate panel: arc-length columns up to 80 + lam 1e-5 (SPEC tail ncmax/lam): its lower round 3.0 -> 1.6 mm worst,
  plate panel 89.1 -> 93.6 % within 1 mm. Same on the front bumper made it worse (95.1 -> 94.2): not used.
- Front wing groove (the 'raised band'): really a groove 7.5 mm deep (upper ridge y 0.637, bottom 0.606, lower ridge
  0.575). The wing's panel fit had it 3 mm shallow. The wing band (frontband_build.py, FB_SIDE=wing) now reaches up to
  y 0.65 (FB_WING_YTOP; 0.655-0.67 pinch the outline into several loops) -> groove within 0.5 mm. assemble.py drops wing
  triangles wholly inside the band's outline (side view) - wing box 95.8 % of Kunos vertices within 1 mm.
- LEFT on the wing: the groove's chamfered front end by the arch is still the wing's soft surface; a faint seam along
  the band's top edge.
- 26 Nov: the groove's FRONT END tried three ways, all worse, all left OFF (defaults reproduce the 25 Nov band exactly):
  FB_WALL=1 + FB_WALL_ROWS=1 (rows run on over Kunos's skin ahead: the flare skin is lumpy -> a blob, 86.9 %);
  FB_WALL=1 + FB_CUT=1 (outline from the wider skin clamped on the groove-end line: the trimmed face meshes coarse
  and blotchy, the wing's teeth show along the cut). Kunos's end = the lower flank stops at z 0.90, the upper flank on
  a diagonal to the ridge end (z 0.96), a flat chamfer face ahead. NEXT TRY (if wanted): the chamfer as its own ruled
  face between the band's cut edge and the chamfer's front edge, and the wing clipped exactly on that edge (not by
  whole triangles).
- 26 Nov (later): the groove END done properly. Kunos's end = three vertices A (ridge end z 956.6 y 635.1), B (lower
  ridge end 899.0 / 579.4), C (groove bottom end 905.9 / 608.6). frontband_build (wing): band outline cut EXACTLY on
  B-C-A (shapely), trim points' x on the grid surface; row vertices past the end line dropped (they kinked the rows: a
  streak); top row = Kunos's skin at y 0.65 (the old 'row 650' linked two heights: band 3.9 mm low at its top); spans
  between tight rows (ridge -> top, both flanks) straight + 1.5 mm columns (the curve rang 1.4 mm); 10 mm stations;
  B-rep tessellation 0.01 (scallops on the ridge were shading only). wingend.py (assemble.py): the wing clipped
  EXACTLY on the band outline with B-A straight (crossing triangles split, no teeth); the end face = strip between the
  band's edge B-C-A and the wing's skin on A-B; the wing feathered onto the band's edge (arch edge above y 0.40 + top
  seam, z > 0.705) and onto Kunos's skin along A-B, normals blended where the band borders. Profiles within ~0.5 mm
  (1.0 max), top seam invisible, end face crisp. Left: a faint light patch beside A; the wing's own crack at y ~0.69.
