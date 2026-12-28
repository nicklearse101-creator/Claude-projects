"""Step 7: Custom Shaders Patch settings: real glass and metallic paint, indicators, reversing lamp, headlight beams, the two extra dials, clock, opening parts, wipers. ext.py WORK_FOLDER"""
import sys, os, json
W = sys.argv[1]; ID = 'vauxhall_nova_gte_1989'; CAR = W+'/car/'+ID; os.makedirs(CAR+'/extension', exist_ok=True); d = json.load(open(W+'/dials.json')); q = json.load(open(W+'/needles.json'))
clk = lambda n: round(q[n]-90, 1)
an = '\n'.join(f"""[ANIMATION_{i}]
INPUT=EXTRA_{s}
INPUT_MIN=0
INPUT_MAX=1
INPUT_LAG_UP=0.95
INPUT_LAG_DOWN=0.95
INPUT_ROUND=0.01
INPUT_ROUND_MODE=ROUND
FILE={f}
INPUT_AS_PROGRESS=1
LOOP_WHILE_ACTIVE=0
HOLD_STATE=0
BLEND_STATE=0
AFFECTS_INTERIOR_SHAPE=1
""" for i, (s, f) in enumerate((('A', 'car_hood.ksanim'), ('B', 'car_trunk.ksanim'), ('C', 'car_door_L.ksanim'), ('D', 'car_door_R.ksanim'))))
ind = '\n'.join(f"""[EMISSIVE_TURNSIGNAL_{S}_{i}]
NAME={n}_{S[0]}
COLOR={c}
LAG=0.5
SIMULATE_HEATING=0.5
LOCATION={loc}
""" for S in ('LEFT', 'RIGHT') for i, (n, c, loc) in enumerate((('LIGHT_FIND', '34, 12, 0.3', 'FRONT'), ('LIGHT_IND', '34, 14, 0.5', 'REAR'), ('LIGHT_REP', '34, 14, 0.5', 'FRONT'))))
t = f"""; Vauxhall Nova GTE 1989. Written by tools/nova4/ac/ext.py
[BASIC]
HEADLIGHTS_ARE_HEADLIGHTS=1
LIGHT_DAMAGE_SPEED_MIN=400
LIGHT_DAMAGE_SPEED_MAX=500
IS_LOW_BEAM_AVAILABLE=1

[INCLUDE: common/materials_carpaint.ini]
CarPaintMaterial=Paint
CarPaintVersionAware=5

[Material_CarPaint_Metallic]
ApplyTilingFix=1

[INCLUDE: common/materials_glass.ini]
ExteriorGlassFilmedMaterials=Glass_side, Glass_screen
ExteriorGlassTintedMaterials=Glass_roof

{ind}
[EMISSIVE_REVERSE_0]
NAME=LIGHT_REVERSE
COLOR=34, 33, 30
LAG=0.5
SIMULATE_HEATING=0.4
LOCATION=REAR

; the headlight beams are made by damage.lua, one a side, so a smashed lamp lights nothing
[LIGHT_HEADLIGHT_0]
ACTIVE=0

[LIGHT_BRAKE_0]
BOUND_TO=LIGHT_TAIL_L
COLOR=9, 0.25, 0.05, 1
OFF_COLOR=2, 0.05, 0.01, 1
DIRECTION=0, -0.1, -1
POSITION=0.63, 0.77, -1.72
RANGE=5
SPOT=150
FADE_AT=120
FADE_SMOOTH=20

[LIGHT_BRAKE_1]
BOUND_TO=LIGHT_TAIL_R
COLOR=9, 0.25, 0.05, 1
OFF_COLOR=2, 0.05, 0.01, 1
DIRECTION=0, -0.1, -1
POSITION=-0.63, 0.77, -1.72
RANGE=5
SPOT=150
FADE_AT=120
FADE_SMOOTH=20

; crash damage: dents, broken lamps and glass, loose bumpers
[SCRIPTABLE_DISPLAY_0]
ACTIVE=1
MESHES=DMG_SENSOR_black_mat
RESOLUTION=4, 4
DISPLAY_POS=0, 0
DISPLAY_SIZE=4, 4
KEEP_BACKGROUND=1
SKIP_FRAMES=0
SCRIPT=damage.lua

; battery and oil pressure: the two dials the game itself does not drive
[ANALOG_INDICATOR_0]
INPUT=BATTERY
OBJECT_NAME=ARROW_VOLTS
MIN_VALUE=8
LUT=(|8={d['volts'][0]}|16={d['volts'][1]}|)

[ANALOG_INDICATOR_1]
INPUT=OIL_PRESSURE
OBJECT_NAME=ARROW_OIL
MIN_VALUE=0
LUT=(|0={d['oil'][0]}|5={d['oil'][1]}|)

[ANALOG_INDICATOR_2]
INPUT=TIME_HOURS
OBJECT_NAME=CLOCK_HOUR
MIN_VALUE=0
LUT=(|0={clk('CLOCK_HOUR')}|12={clk('CLOCK_HOUR')+360}|24={clk('CLOCK_HOUR')+720}|)

[ANALOG_INDICATOR_3]
INPUT=TIME_MINUTES
OBJECT_NAME=CLOCK_MIN
MIN_VALUE=0
LUT=(|0={clk('CLOCK_MIN')}|60={clk('CLOCK_MIN')+360}|)

; bonnet, tailgate and doors: extra options A, B, C and D
[EXTRA_SWITCHES]
SWITCH_A=Bonnet
SWITCH_B=Tailgate
SWITCH_C=Left door
SWITCH_D=Right door

{an}
[WIPERS_TRACE_0]
SURFACE=BODY_Glass_screen
WIPERS=WIPER_L_rubber, WIPER_R_rubber

[WIPERS_TRACE_1]
SURFACE=TAILGATE_Glass_side
WIPERS=WIPER_REAR_rubber
"""
import shutil; shutil.copy2(os.path.dirname(os.path.abspath(__file__))+'/damage.lua', CAR+'/extension/damage.lua'); open(CAR+'/extension/ext_config.ini', 'w', encoding='utf8', newline='\n').write(t); print('ext_config written')
