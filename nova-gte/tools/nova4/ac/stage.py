"""Step 8: everything else a car folder needs. Arms, driver seat, sound, shadows and badge come from the kept 27 Dec version (made with car_fill); skins and ui are written here. stage.py WORK_FOLDER"""
import sys, os, json, shutil
from PIL import Image
W = sys.argv[1]; ID = 'vauxhall_nova_gte_1989'; CAR = W+'/car/'+ID; OLD = 'D:/SteamLibrary/steamapps/common/assettocorsa/content/cars/'+ID; KEEP = W+'/keep'
if not os.path.exists(KEEP):
    os.makedirs(KEEP+'/animations'); shutil.copytree(OLD+'/sfx', KEEP+'/sfx')
    for f in ('driver_base_pos.knh', 'animations/steer.ksanim', 'animations/shift.ksanim', 'body_shadow.png', 'tyre_0_shadow.png', 'tyre_1_shadow.png', 'tyre_2_shadow.png', 'tyre_3_shadow.png', 'logo.png', 'data/driver3d.ini', 'data/ambient_shadows.ini', 'ui/badge.png', 'ui/ui_car.json'): shutil.copy2(OLD+'/'+f, KEEP+'/'+os.path.basename(f) if not f.startswith('animations') else KEEP+'/'+f)
for d in ('ui', 'skins', 'animations', 'data'): os.makedirs(CAR+'/'+d, exist_ok=True)
shutil.copytree(KEEP+'/sfx', CAR+'/sfx', dirs_exist_ok=True); [shutil.copy2(KEEP+'/animations/'+f, CAR+'/animations/'+f) for f in ('steer.ksanim', 'shift.ksanim')]
for f in ('driver_base_pos.knh', 'body_shadow.png', 'tyre_0_shadow.png', 'tyre_1_shadow.png', 'tyre_2_shadow.png', 'tyre_3_shadow.png', 'logo.png'): shutil.copy2(KEEP+'/'+f, CAR+'/'+f)
[shutil.copy2(KEEP+'/'+f, CAR+'/data/'+f) for f in ('driver3d.ini', 'ambient_shadows.ini')]; shutil.copy2(KEEP+'/badge.png', CAR+'/ui/badge.png')
if not os.path.exists(CAR+'/collider.kn5'): shutil.copy2(OLD+'/collider.kn5', CAR+'/collider.kn5')
u = json.load(open(KEEP+'/ui_car.json', encoding='utf8')); crank = [(1000, 76), (1500, 94), (2000, 110), (2500, 124), (3000, 133), (3400, 135), (4000, 134), (4500, 134), (5000, 133), (5500, 128), (5600, 126), (6000, 118)]
u.update(name='Vauxhall Nova GTE 1989', version='5.1', description='Vauxhall Nova GTE 1.6, 1989, UK right-hand drive, factory 14-inch alloys on 175/65 tyres.<br><br>Doors, bonnet and tailgate open with extra options A (bonnet), B (tailgate), C (left door) and D (right door), or with the Nova Controls app.', author='Nik')
u['torqueCurve'] = [[str(r), str(t)] for r, t in crank]; u['powerCurve'] = [[str(r), str(round(t*r*2*3.14159265/60/745.7))] for r, t in crank]; u['specs'].update(bhp='99bhp', torque='135Nm', weight='834kg', topspeed='188km/h', acceleration='9.5s 0-100', pwratio='8.42kg/hp'); json.dump(u, open(CAR+'/ui/ui_car.json', 'w', encoding='utf8'), indent=2, ensure_ascii=False)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S = {'gunmetal_grey': ('Steel Grey metallic', (58, 66, 74), 1)}
for k, (n, c, p) in S.items(): d = CAR+'/skins/'+k; os.makedirs(d, exist_ok=True); json.dump(dict(skinname=n, drivername='', country='Great Britain', team='', number='', priority=p), open(d+'/ui_skin.json', 'w'), indent=2); pv = W+'/preview_'+k+'.jpg'; os.path.exists(pv) and shutil.copy2(pv, d+'/preview.jpg'); im = Image.new('RGB', (64, 64), c); im.save(d+'/livery.png')
print('staged', sum(len(f) for *_, f in os.walk(CAR)), 'files')
