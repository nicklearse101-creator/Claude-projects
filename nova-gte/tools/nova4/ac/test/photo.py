import sys
sys.stdout.reconfigure(encoding='utf8',errors='replace')
"""Automatic pictures and measurements in the real game: a temporary copy of the car under a test name, a temporary script app, settings put back afterwards. photo.py SHOTSET [--nocopy]"""
import sys,os,shutil,subprocess,time,re,configparser
AC='D:/SteamLibrary/steamapps/common/assettocorsa'; DOC='D:/Documents/Assetto Corsa'; HERE='D:/ClaudeData/tmp/nova_ac'; ID='vauxhall_nova_gte_1989'; TEST='zz_nova_build_test'
sys.path.insert(0,HERE); import shotsets
name=sys.argv[1]; S=shotsets.SETS[name]; limit=sum(s.get('wait',1.2)+1.5+(95 if s.get('drive') else 22 if s.get('crash') else 0) for s in S)+45
def lua(v):
    if isinstance(v,dict): return '{'+','.join(('[%s]=%s'%(k,lua(x)) if isinstance(k,int) else '%s=%s'%(k,lua(x))) for k,x in v.items())+'}'
    if isinstance(v,(list,tuple)): return '{'+','.join(map(lua,v))+'}'
    if isinstance(v,bool): return str(v).lower()
    return repr(v)
assert not subprocess.run('tasklist',capture_output=True,text=True).stdout.lower().count('acs.exe'),'the game is already running'
car=AC+'/content/cars/'+TEST; src=HERE+'/out/car/'+ID
if '--nocopy' not in sys.argv:
    if os.path.exists(car): assert os.path.exists(car+'/.nova_build_test'); shutil.rmtree(car)
    shutil.copytree(src,car,ignore=shutil.ignore_patterns('sfx')); f=car+'/extension/damage.lua'; os.path.exists(f) and open(f,'r+',encoding='utf8').close(); q=open(f,encoding='utf8').read().replace('local DEBUG = false','local DEBUG = true'); q=q.replace('local TEST = nil ','local TEST = '+S[0]['env']['hits']+' ') if S[0].get('env',{}).get('hits') else q; open(f,'w',encoding='utf8').write(q); open(car+'/.nova_build_test','w').write('temporary test copy, safe to delete')
app=AC+'/apps/lua/NovaPhoto'; os.makedirs(app,exist_ok=True)
t=open(HERE+'/photo.lua').read().replace('SHOTS_HERE',lua({i+1:s for i,s in enumerate(S)})).replace('LIMIT',str(limit)).replace('TMODE',S[0].get('env',{}).get('mode','')).replace('BRK',os.environ.get('BRK','.5')).replace('STEERK',os.environ.get('STEERK','2')).replace('SIDE_SIGN',os.environ.get('SIDE','1')); open(app+'/NovaPhoto.lua','w').write(t)
open(app+'/manifest.ini','w').write('[ABOUT]\nNAME=Nova Photo\nAUTHOR=build tool\nVERSION=1.0\nDESCRIPTION=temporary\nREQUIRED_VERSION=0\n\n[CORE]\nLAZY=NONE\n\n[WINDOW_...]\nID=main\nNAME=Nova Photo\nFUNCTION_MAIN=windowMain\nSIZE=100,50\n')
keep={}
assert 'zz_nova' not in open(DOC+'/cfg/race.ini',encoding='utf8',errors='replace').read(),'settings from an interrupted run: restore good/ first'
for f in ('race.ini','video.ini'): keep[f]=open(DOC+'/cfg/'+f,'rb').read(); shutil.copy2(DOC+'/cfg/'+f,HERE+'/keep_'+f+'.'+str(int(time.time())))
def setv(f,sec,**kv):
    p=DOC+'/cfg/'+f; L=open(p,encoding='utf8',errors='surrogateescape').read().split('\n'); a=next((i for i,l in enumerate(L) if l.strip()=='['+sec+']'),None)
    if a is None: L+=['['+sec+']']; a=len(L)-1
    b=next((i for i in range(a+1,len(L)) if L[i].startswith('[')),len(L))
    for k,v in kv.items():
        i=next((i for i in range(a+1,b) if L[i].split('=')[0].strip()==k),None)
        if i is None: L.insert(a+1,'%s=%s'%(k,v)); b+=1
        else: L[i]='%s=%s'%(k,v)
    open(p,'w',encoding='utf8',errors='surrogateescape',newline='\n').write('\n'.join(L))
import signal
signal.signal(signal.SIGTERM,lambda *a: sys.exit(1))
P=None
try:
    env=S[0].get('env',{}); setv('race.ini','RACE',MODEL=TEST,SKIN='gunmetal_grey',CARS=1,TRACK=env.get('track','ks_barcelona'),CONFIG_TRACK=env.get('layout','layout_moto')); setv('race.ini','CAR_0',MODEL='-',SKIN='gunmetal_grey'); setv('race.ini','REMOTE',ACTIVE=0); setv('race.ini','LIGHTING',SUN_ANGLE=env.get('sun',24)); setv('race.ini','WEATHER',NAME='sol_01_clear'); setv('race.ini','SESSION_0',NAME='Practice',TYPE=1,DURATION_MINUTES=0,SPAWN_SET=env.get('spawn','HOTLAP_START'))
    setv('video.ini','VIDEO',FULLSCREEN=0,WIDTH=1920,HEIGHT=1080)
    if 'steam.exe' not in subprocess.run('tasklist',capture_output=True,text=True).stdout.lower():
        subprocess.Popen(['C:/Program Files (x86)/Steam/steam.exe','-silent'],creationflags=8); print('Steam started',flush=True); time.sleep(20)
    [os.remove(HERE+'/shots/'+s['n']+'.jpg') for s in S if os.path.exists(HERE+'/shots/'+s['n']+'.jpg')]
    t0=time.time(); P=subprocess.Popen([AC+'/acs.exe'],cwd=AC); log=DOC+'/logs/custom_shaders_patch.log'; seen=0
    while time.time()-t0<min(limit+40,95):
        time.sleep(2)
        if P.poll() is not None: break
        try: x=open(log,encoding='utf8',errors='replace').read()
        except OSError: continue
        if 'Crashed: unhandled' in x and time.time()-os.path.getmtime(log)<60 and time.time()-t0>12: print('!! THE GAME CRASHED'); time.sleep(2); break
        n=x.count('NOVAPHOTO SHOT')
        if n!=seen: seen=n
        if 'NOVAPHOTO DONE' in x and time.time()-os.path.getmtime(log)<60 and time.time()-t0>20: time.sleep(4); break
    print('game time %.0f s, pictures %d of %d, exit %s'%(time.time()-t0,seen,len(S),P.poll()),flush=True)
finally:
    if P and P.poll() is None: P.terminate(); P.wait(20)
    for f,b in keep.items(): open(DOC+'/cfg/'+f,'wb').write(b)
    shutil.rmtree(app)
    if '--keep' not in sys.argv and os.path.exists(car+'/.nova_build_test'): shutil.rmtree(car)
x=open(DOC+'/logs/custom_shaders_patch.log',encoding='utf8',errors='replace').read(); open(HERE+'/shots/'+name+'.log','w',encoding='utf8').write(x); shutil.copy2(DOC+'/logs/log.txt',HERE+'/shots/'+name+'_ac.log')
for l in x.splitlines():
    if 'Nova damage' in l or 'NOVADMG' in l or 'CRASH' in l or ('damage' in l and '🚨' in l) or 'damage.lua' in l: print(l[max(0,l.find('NOVA')):][:260])
    if 'NOVAPHOTO DRIVE' in l or 'AT60MPH' in l and ('ARROW' in l or 'fps' in l) or ' fps ' in l: print(l[l.index('NOVAPHOTO'):][:420])
    if 'NOVAPHOTO' in l and ('started' in l or 'TIMEOUT' in l or 'nil' not in l and 'SHOT' in l): print(l[-160:])
    if ('rror' in l and 'ova' in l) or 'NovaPhoto' in l and '❌' in l: print('!!',l[-260:])

# TESTHITS: shotsets may give env hits='{ mend = seconds, {t=,x=,y=,z=,dx=,dz=,mph=} }'
