# How the crash damage works on the Nova GTE (Assetto Corsa + CSP)

Written 31 Dec 2026 from the build scripts and the script installed in the game.

**In one line:** the game does the scratches, and a CSP Lua script (`damage.lua`) moves the real points of the body panels, swaps in broken lamps and glass that are already in the model, and tilts the loose parts.

There are no separate "damaged" body panels. Dents are worked out live for each hit.

## Files

| What | Where |
|---|---|
| Damage script, live | `content/cars/vauxhall_nova_gte_1989/extension/damage.lua` |
| Damage script, repo | `tools/nova4/ac/damage.lua` (**older than the live one, see the end**) |
| List of bendable meshes | `extension/damage_parts.lua`, made by `damage_parts()` in `build.py` |
| Broken lamps, glass, cracks | `broken()` in `tools/nova4/ac/build.py` |
| Extra points in the panels | `refine()` in `build.py` |
| Scratch, crack and mask textures | `damage()` in `tools/nova4/ac/tex.py` |
| Hook into CSP | `tools/nova4/ac/ext.py` -> `extension/ext_config.ini` |
| Scratch settings | `data/damage.ini`, written by `data.py` |

## 1. The model

### Points to bend
A big flat panel with few points cannot dent. `refine()` halves every long edge on the outside panels until none is over **45 mm** (28 mm on number plates). Each edge is judged on its own, so neighbouring triangles always match and no gaps open.

### Node names
Origin is the car's; x = left, y = up, z = forward, in metres.

| Node | Use |
|---|---|
| `BODY`, `DOOR_L/R`, `BONNET`, `TAILGATE` | bend |
| `MOTORHOOD` > `BONNET`, `REAR_HOOD` > `TAILGATE` | the game's damage system owns the two outer nodes, so the opening parts hang on their own nodes below |
| `FRONT_BUMPER`, `REAR_BUMPER` | bend a little, then hang |
| `DMIRROR_L/R` | knocked round, not bent |
| `LAMP_FL/FR/RL/RR` | good lamps |
| `LAMPX_FL/FR/RL/RR` | smashed lamps, hidden |
| `SHARD_DL/DR/QL/QR/T` | glass left in the frames (doors, rear quarters, tailgate), hidden |
| `CRACK_L/R/ALL` | cracked windscreen layers, hidden |
| `DMG_SENSOR` | one tiny hidden triangle that keeps the script running |

### Broken parts (made by script)
- **Lamps:** dull reflector with no lens, plus jagged lens pieces. The lens is split into 46 random cells; cells near the edge mostly stay, middle ones mostly go. Dead versions of the lens colours are used.
- **Side and rear glass:** the pane's outer edge is found, then small random shards are built along it, pointing inwards.
- **Windscreen:** it is laminated, so it cracks and stays in. The crack layers are copies of the screen 1.2 mm outside and 4.5 mm inside, with a see-through crack texture.

### Paint and scratches
- Shader: `ksPerPixelMultiMap_damage_dirt`.
- `Nova_Damage.dds` = scrapes, `Nova_DamageNM.dds` = light creasing, `Nova_DamageMask.dds` = which side each spot belongs to.
- Mask channels: **red left, green rear, blue right, alpha front**. Zones overlap at the corners, because the game may book a corner hit to the side.
- `damage.ini`: scratches start at 4 km/h and are full at 75.

## 2. Running the script

```ini
[SCRIPTABLE_DISPLAY_0]
ACTIVE=1
MESHES=DMG_SENSOR_black_mat
RESOLUTION=4, 4
DISPLAY_POS=0, 0
DISPLAY_SIZE=4, 4
KEEP_BACKGROUND=1
SKIP_FRAMES=0
SCRIPT=damage.lua
```

It is a 4x4 pixel "display" on the sensor triangle. Nothing is drawn; it just gives the script an update every frame.

`damage_parts.lua` has one line per mesh:

```lua
{ n = "{ BONNET_alloy & lod:A }", x = 0, y = 0.892, z = 0.726, b = { box min xyz, max xyz }, up = true },
```

- `x, y, z` = where its node sits, so mesh points can be turned into car positions
- `b` = the box it fills, used to skip meshes a hit cannot reach
- `up` = bonnet, folds upwards; `deep` = engine bay
- `k` = how much it crumples: steel 1, bumpers 0.28, lamps and glass 0.15, mirrors 0

The live script bends LOD A and B outside meshes only. The engine is left alone, except the front valance, which is part of the `ENGINE_under` mesh.

## 3. What happens in a hit

1. **Measure it.** While `car.collidedWith >= 0`, collect up to 24 contact points and the biggest change in the car's speed. The hit ends after 0.06 s with no contact, or 0.22 s in total.
2. **Severity = speed lost in the hit**, not the speed being driven. Speed gained by bouncing back is mostly ignored.
3. **Find the spot** from the contact points furthest out on the struck side. Zone: 1 front, 2 rear, 3 left, 4 right.
4. **Set the depth:**

| Speed lost (mph) | Pushed in |
|---|---|
| under 10 | nothing bends, scratches only |
| 10 | 12 mm |
| 15 | 40 mm |
| 20 | 85 mm |
| 30 | 190 mm |
| 45 | 290 mm |
| 60 | 340 mm |

Side hits stop at 130 mm. No point ever moves more than 400 mm in total. The last 12 hits are kept and added together.

5. **Bend the points.** Each point moves along the push direction, most at the contact and fading out with distance. Front and rear hits fade to nothing before the cabin.
6. **Add folds.** Two rounded zigzag patterns with wandering lines, about 20-30 cm and 14-18 cm apart, different for every hit. Finer than that looked blocky. Doors get a bowl with a few long creases.
7. **Fix the shading.** Two nearby positions on the surface are bent as well, and the new normal comes from them. Without this a dent hardly shows.
8. **Upload** with `alterVertices()`, one finished panel at a time. Work is limited to about **1.25 ms a frame**, nearest LOD and outside panels first, so there is no freeze.

## 4. What breaks, and when

| Part | Trigger (speed lost) |
|---|---|
| Lamp | its spot moves over 45 mm, or a hit over 14 mph right by it. Its headlight beam goes out too |
| Mirror | side hit over 14 mph near it |
| Door / quarter glass | side hit over 24 mph near it |
| Tailgate glass | rear hit over 30 mph |
| Bonnet lifts | front, over 26 mph (0.8 to 4.5 degrees) |
| Tailgate lifts | rear, over 30 mph (0.8 to 5 degrees) |
| Bumper loose | over 30 mph (1.2 degrees), hanging by 45 (5.2 degrees). It bounces on a spring with the car's movement |
| Windscreen cracks one side | front over 32, side over 34 mph |
| Windscreen cracks all over | front over 42, side over 45 mph |

The headlight beams are made in the script, one a side, so a smashed lamp lights nothing. That is why `LIGHT_HEADLIGHT_0` is off in `ext_config.ini`.

**Repair:** when the game's own damage stays at zero for 1 second, the original points go back, good lamps and glass return, and loose parts reset.

## 5. Doing it on another car

1. Name the nodes as above, with bonnet and tailgate below `MOTORHOOD` / `REAR_HOOD`.
2. Refine the outside panels to 45 mm edges or less.
3. Build the broken lamps, shards and crack layers, and the sensor triangle.
4. Generate `damage_parts.lua` from the finished kn5, never by hand.
5. Add the `SCRIPTABLE_DISPLAY` block and copy `damage.lua`.
6. Change the numbers that are the Nova's own: `LAMPS` and `PANES` positions, zone limits in `process()` (z 1.55 / 0.9), the cabin fade in `push()`, limits in `panelPush()`, bumper pivot (0.70 m), beam positions in `headlights()`.

## 6. Lessons

- `VertexBuffer:clone()` fails in this CSP build. Read the vertices twice instead: one copy to keep, one to change.
- Never upload a half-bent panel.
- Everything runs inside `pcall`: if the script fails it writes one line to the log and stops, and the game carries on.
- For testing, set `DEBUG = true` (log lines start `NOVADMG`) and use `TEST` to fake hits; `tools/nova4/ac/test/photo.py` does this.

## 7. What is not proven

- The first version (v5.1) was driven into a barrier at 9, 27 and 40 mph. Side (29 mph) and rear (36 mph) hits were faked by script.
- Two-car hits and online are **not tested**.
- Depths and trigger speeds are judged estimates, not crash data.
- **The live `damage.lua` (30 Dec, 387 lines) is newer than the repo copy (276 lines) and is not in git.** This document describes the live one. The tests above are on record for the older version only. `ext.py` copies the repo version into the car, so a rebuild would put the old script back unless the live one is saved first.
