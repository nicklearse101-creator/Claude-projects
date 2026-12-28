# Nova v5.1 in Assetto Corsa (28 Dec 2026)

Installed from `blender/nova_v4.blend` by the scripts in `tools/nova4/ac/`. Working files: `D:/ClaudeData/tmp/nova_ac/out` (all of it can be made again).

    cd tools/nova4/ac
    ./run.sh dump          # model and opening positions out of Blender
    ./run.sh ao            # baked shading (graphics card, 80 s)
    ./run.sh lods B; ./run.sh lods C; ./run.sh lods D; ./run.sh lods LR
    ./run.sh tex; ./run.sh build; ./run.sh ext; ./run.sh data; ./run.sh stage
    then car_check, then car_install (script library)

Pictures and measurements in the real game: `test/photo.py SET` (sets in `shotsets.py`). It uses a test copy of the car and puts Nik's settings back. Stop it only through its own limits:
killed from outside it cannot restore race.ini and video.ini (happened once; it now refuses to start on top of leftovers).

## Causes of the faults in the 27 Dec version
| Seen | Cause |
| --- | --- |
| Rear wheels turned in | The rear toe link was not parallel to the trailing arms and the car sank 100 mm onto its bump stops: 8 degrees of toe-in a wheel. Link now parallel, ROD_LENGTH carries the weight |
| Blotchy, flat | 16-pixel colours, no surface detail, no baked shading |
| No tail lamps | The coloured lens sheets are the lenses' inside faces, so they were never drawn |
| Speedo wrong | Hung straight down at rest. The game ignores a LUT line under SPEED_INDICATOR: the curve must be `data/analog_speed_curve.lut` |
| Too much torque | Brochure crank figures used as torque at the wheels |
| Doors and lights moving by themselves | A test left inside the Nova Controls app |

## Measured in the game
0-60 mph 9.2 to 10.2 s (Autocar 9.1), top speed 187.6 km/h after 60 s and still creeping up (188 sourced), speedo right at 30, 50 and 60 mph, rear toe 0.00 at every speed, settles about 0.5 s after a flick at 60 mph.
230 fps against 256 for the abarth500 in the same spot at 1080p.

## Crash damage (`damage.lua`)
Severity = speed lost in the hit, not the car's speed. Under 10 mph nothing bends. Tested by driving into a barrier at 9, 27 and 40 mph, and with made-up side (29) and rear (36) hits. Repairs itself when the game clears its damage.
- `VertexBuffer:clone()` fails in this CSP build: read the vertices twice instead.
- The damage system owns nodes called MOTORHOOD and REAR_HOOD: opening parts must hang below them on their own nodes.
- A corner hit may be booked to the side, so scuff zones overlap at the corners (mask: red left, green rear, blue right, alpha front).

## Estimates
Torque below 2500 rpm, 0.87 driveline factor, throttle curve, engine inertia, wiper sweep (85 degrees), damage depths and thresholds.

## Not done
Two-car collisions, online, other weather and tracks not tested. Sound is borrowed. Gear lever does not move. Springs and arms do not follow the wheels. One colour only.
