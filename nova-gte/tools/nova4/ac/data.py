"""Step 6: physics and settings. Starts from the project's own data folder (car/.../data) and writes the finished one beside the model. data.py WORK_FOLDER"""
import sys, os, re, json, shutil
W = sys.argv[1]; ID = 'vauxhall_nova_gte_1989'; ROOT = 'D:/Claude/vauxhall_nova_gte_1989'; SRC = ROOT+'/car/'+ID; CAR = W+'/car/'+ID; D = CAR+'/data'; VERSION = 'v5.1'
os.makedirs(D, exist_ok=True); [os.remove(D+'/'+f) for f in os.listdir(D)]; [shutil.copy2(SRC+'/data/'+f, D+'/'+f) for f in os.listdir(SRC+'/data') if f != 'proview_nodes.ini']
def ini(f, sec, **kv):
    """change values in place, keep every comment that still applies. KEY='value ; note' replaces the note too"""
    p = D+'/'+f; L = open(p, encoding='utf8').read().split('\n'); a = next(i for i, l in enumerate(L) if l.strip().startswith('['+sec+']')); b = next((i for i in range(a+1, len(L)) if L[i].startswith('[')), len(L))
    for k, v in kv.items():
        i = next((i for i in range(a+1, b) if re.match(k+r'\s*=', L[i])), None); n = '%s=%s' % (k, v) if ';' in str(v) or i is None or ';' not in L[i] else '%s=%s\t\t; %s' % (k, v, L[i].split(';', 1)[1].strip())
        if i is None: L.insert(a+1, n); b += 1
        else: L[i] = n
    open(p, 'w', encoding='utf8', newline='\n').write('\n'.join(L))
wr = lambda f, t: open(D+'/'+f, 'w', encoding='utf8', newline='\n').write(t.lstrip('\n'))
# ------------------------------------------------------------ engine
# Crank figures are the brochure's (135 Nm at 3400, 74 kW at 5600). The game wants torque AT THE WHEELS: 0.87 of them (gearbox and driveshaft losses, ESTIMATE), and a carburettor-era
# 8-valve engine pulls softly below 2500. With the brochure Cd this gives 117 mph flat out (SOURCED 117) and about 9.6-9.9 s to 60 (SOURCED 9.1, best road test).
T = [(0, 28), (500, 42), (1000, 66), (1500, 82), (2000, 96), (2500, 108), (3000, 115.5), (3400, 117.5), (4000, 117), (4500, 116.5), (5000, 115.5), (5500, 111.5), (5600, 109.6), (6000, 102.6), (6200, 97), (6600, 70), (7000, 0)]
wr('power.lut', '\n'.join('%d|%g' % t for t in T)+'\n'); wr('throttle.lut', '\n'.join('%d|%d' % t for t in ((0, 0), (10, 6), (20, 14), (30, 23), (40, 33), (50, 44), (60, 55), (70, 67), (80, 79), (90, 90), (100, 100)))+'\n')
ini('engine.ini', 'HEADER', POWER_CURVE='power.lut\t\t; torque at the wheels, 0.87 of the brochure crank curve, softer below 2500 (ESTIMATE)'); ini('engine.ini', 'ENGINE_DATA', INERTIA='0.13\t\t; flywheel and crank, ESTIMATE in the 0.12-0.165 range of the game\'s own 1.4-1.6 cars')
# ------------------------------------------------------------ suspension
# The car used to sink about 100 mm onto its bump stops, and the rear toe link then steered both rear wheels inwards (8 degrees each). ROD_LENGTH now carries the weight so it stands at the drawn
# height, and the rear link runs parallel to the trailing arms: the real twist beam does not steer as it moves.
RF, RR_ = (json.load(open(W+'/rods.json')) if os.path.exists(W+'/rods.json') else (.1036, .0814))
ini('suspensions.ini', 'FRONT', ROD_LENGTH='%.4f\t\t; takes the static weight: the car stands with level arms, measured in the game' % RF, PACKER_RANGE='%.3f' % (RF+.085))
ini('suspensions.ini', 'REAR', ROD_LENGTH='%.4f\t\t; takes the static weight, measured in the game' % RR_, PACKER_RANGE='%.3f' % (RR_+.090), WBCAR_STEER='-0.100, -0.005, 0.480\t\t; parallel to the trailing arms: no steering as the axle moves', WBTYRE_STEER='-0.100, -0.005, 0.000', TOE_OUT='-0.00028\t\t; Haynes 0-4 mm total toe-in: about 0.16 deg a side (SOURCED range)', STATIC_CAMBER='-1.1\t\t; Haynes -0.67..-1.58 deg (SOURCED range)')
ini('car.ini', 'INFO', SCREEN_NAME='Vauxhall Nova GTE 1989 '+VERSION); ini('car.ini', 'BASIC', GRAPHICS_OFFSET='0,-0.4995,-0.2811\t\t; model origin = ground midway between axles; physics origin = CG', GRAPHICS_PITCH_ROTATION='0'); ini('car.ini', 'GRAPHICS', DRIVEREYES='-0.266,1.124,-0.202\t\t; RHD, set from the seat and wheel', MIRROR_POSITION='0.0,1.20,0.20', BONNET_CAMERA_POS='0.0,1.02,0.62', BUMPER_CAMERA_POS='0.0,0.50,1.80')
ini('car.ini', 'FUELTANK', POSITION='0,-0.16,-0.98\t\t; under the rear seat, from the model')
# ------------------------------------------------------------ dials: angles read off the instrument picture (degrees anticlockwise from three o'clock; the needles turn clockwise)
N = json.load(open(W+'/needles.json')); rest = lambda n: N[n] % 360; cw = lambda n, a: round(rest(n)-(a % 360), 2)
sp = [(23, 231.3), (32.19, 217), (48.28, 194.5), (64.37, 168), (80.47, 142), (96.56, 116.5), (112.65, 90), (128.75, 64.5), (144.84, 40.5), (160.93, 16), (177.03, -8.5), (193.12, -34), (205, -52)]; un = lambda n, a: round(rest(n)-a, 2)
speed = '(0=%g|' % un('ARROW_SPEED', 231.3)+'|'.join('%g=%g' % (k, un('ARROW_SPEED', a)) for k, a in sp)+')'
rp = lambda k: 232.4-40.4*k; sm = lambda n, f: un(n, 132.5-82*f)                          # small dials sweep from the left mark to the right mark
wr('analog_instruments.ini', f"""
; Every needle was measured against the printed scale. The speedometer rests on its stop (about 14 mph) like the real one.
[RPM_INDICATOR]
OBJECT_NAME=ARROW_RPM
OBJECT_NAME_MAX=
ZERO={un('ARROW_RPM', rp(0))}
STEP=0.0404
MIN_VALUE=0
LUT=(0={un('ARROW_RPM', rp(0))}|7000={un('ARROW_RPM', rp(7))}|7300={un('ARROW_RPM', rp(7.3))})

; the real scale is uneven, so the angles are in analog_speed_curve.lut (km/h|degrees); a LUT line here is ignored by the game
[SPEED_INDICATOR]
OBJECT_NAME=ARROW_SPEED
ZERO=0
STEP=1.561
MIN_VALUE=0

[FUEL_INDICATOR]
OBJECT_NAME=ARROW_FUEL
ZERO={sm('ARROW_FUEL', 0)}
STEP={82/42:.4f}
MIN_VALUE=0

[WATER_TEMP]
OBJECT_NAME=ARROW_WATER
ZERO={sm('ARROW_WATER', 0)}
STEP=1
MIN_VALUE=40
LUT=(40={sm('ARROW_WATER', 0)}|60={sm('ARROW_WATER', .2)}|90={sm('ARROW_WATER', .5)}|110={sm('ARROW_WATER', .8)}|125={sm('ARROW_WATER', 1)})
""")
wr('analog_speed_curve.lut', ''.join('%g|%g\n' % (k, un('ARROW_SPEED', a)) for k, a in [(0, 231.3)]+sp))
json.dump(dict(volts=[sm('ARROW_VOLTS', 0), sm('ARROW_VOLTS', 1)], oil=[sm('ARROW_OIL', 0), sm('ARROW_OIL', 1)]), open(W+'/dials.json', 'w'))
# ------------------------------------------------------------ lamps, mirrors, distances
wr('lights.ini', """
[HEADER]
VERSION=3

; the red lens is tail lamp and brake lamp in one: OFF_COLOR is its glow with the lights on
[BRAKE_0]
NAME=LIGHT_TAIL_L
COLOR=60,1.6,0.35
OFF_COLOR=13,0.35,0.08

[BRAKE_1]
NAME=LIGHT_TAIL_R
COLOR=60,1.6,0.35
OFF_COLOR=13,0.35,0.08

[LIGHT_0]
NAME=LIGHT_HEAD_L
COLOR=75,70,58

[LIGHT_1]
NAME=LIGHT_BULB_L
COLOR=300,280,235

[LIGHT_10]
NAME=LIGHT_HEAD_R
COLOR=75,70,58

[LIGHT_11]
NAME=LIGHT_BULB_R
COLOR=300,280,235

[LIGHT_2]
NAME=LIGHT_DIALS
COLOR=1.7,1.6,1.3

[LIGHT_3]
NAME=LIGHT_CLOCK
COLOR=1.5,1.4,1.1

[LIGHT_4]
NAME=ARROW_SPEED_Needle
COLOR=1.6,1.3,0.9

[LIGHT_5]
NAME=ARROW_RPM_Needle
COLOR=1.6,1.3,0.9

[LIGHT_6]
NAME=ARROW_FUEL_Needle
COLOR=1.6,1.3,0.9

[LIGHT_7]
NAME=ARROW_WATER_Needle
COLOR=1.6,1.3,0.9

[LIGHT_8]
NAME=ARROW_VOLTS_Needle
COLOR=1.6,1.3,0.9

[LIGHT_9]
NAME=ARROW_OIL_Needle
COLOR=1.6,1.3,0.9
"""); wr('mirrors.ini', '[MIRROR_0]\nNAME=MIRROR_L\n\n[MIRROR_1]\nNAME=MIRROR_INT\n\n[MIRROR_2]\nNAME=MIRROR_R\n')
L = [('', 0, 18), ('_B', 18, 50), ('_C', 50, 120), ('_D', 120, 2000)]; L = [l for l in L if os.path.exists(CAR+'/'+ID+l[0]+'.kn5')]; L = [(s, a, b if i < len(L)-1 else 2000) for i, (s, a, b) in enumerate(L)]
wr('lods.ini', '[COCKPIT_HR]\nDISTANCE_SWITCH=9\n\n'+'\n'.join('[LOD_%d]\nFILE=%s%s.kn5\nIN=%d\nOUT=%d\n' % (i, ID, s, a, b) for i, (s, a, b) in enumerate(L)))
b = open(D+'/brakes.ini').read(); [b := b.replace('DISK_'+c, 'DISC_'+c) for c in ('LF', 'RF', 'LR', 'RR')]; open(D+'/brakes.ini', 'w', newline='\n').write(b)
wr('damage.ini', '''
; Scratches come from the game, by how hard each side has been hit (km/h). Dents, lamps, glass, bumpers, bonnet and mirrors are done by extension/damage.lua
[SCRATCHES]
MIN_SPEED=4
MAX_SPEED=75

[OSCILLATIONS]
ENABLED=1

[DAMAGE]
INITIAL_LEVEL=20
'''); wr('ambient_shadows.ini', '[SETTINGS]\nWIDTH=1.52\nLENGTH=3.3\n')
print('data written', len(os.listdir(D)), 'files; speed LUT', speed)
