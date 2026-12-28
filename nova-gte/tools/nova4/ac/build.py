"""Step 5: put the car together: node tree, materials, meshes, animations. build.py WORK_FOLDER  ->  WORK_FOLDER/car/vauxhall_nova_gte_1989"""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from mats import *; import kn5w
W = sys.argv[1]; ID = 'vauxhall_nova_gte_1989'; CAR = W+'/car/'+ID; os.makedirs(CAR+'/animations', exist_ok=True); HERE = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(W+'/model.json')); SH = json.load(open(HERE+'/shaders.json')); MN, ON = J['mats'], J['objs']
A3 = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)                                        # Blender x, y, z -> game x, z, -y
ac = lambda p: np.stack([p[..., 0], p[..., 2], -p[..., 1]], -1)
def mac(m):
    """Blender matrix -> game matrix in row form"""
    m = np.asarray(m, float); r = np.eye(4); r[:3, :3] = (A3@m[:3, :3]@A3.T).T; r[3, :3] = A3@m[:3, 3]; return r
unit = lambda a: a/np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
# ---------------------------------------------------------------- materials
MATS = {}
def mat(name, shader, tex, props=None, **k):
    s = SH[shader]; p = dict(s['props']); p.update(props or {}); assert set(p) == {q for q, _ in s['props']}, (name, set(p)-{q for q, _ in s['props']}); MATS[name] = dict(name=name, shader=shader, props=[(q, p[q]) for q, _ in s['props']], samplers=[(a, sl, tex.get(a, {'txNormal': 'flat_nm.dds', 'txDetail': 'white.dds', 'txMaps': 'white.dds', 'txNormalBlur': 'flat_nm.dds'}.get(a))) for a, sl in s['samplers']], **k); assert all(t for *_, t in MATS[name]['samplers']), name
lit = lambda a, d, s, e, c=0., q=5., m=0.: dict(ksAmbient=a, ksDiffuse=d, ksSpecular=s, ksSpecularEXP=e, fresnelC=c, fresnelEXP=q, fresnelMaxLevel=m)
def materials():
    mat('Paint', 'ksPerPixelMultiMap_damage_dirt', dict(txDiffuse='Nova_Skin.dds', txNormal='Nova_DamageNM.dds', txMaps='paint_maps.dds', txDetail='metal_detail.dds', txDamage='Nova_Damage.dds', txDust='Nova_Dust.dds', txDamageMask='Nova_DamageMask.dds'), dict(ksAmbient=.36, ksDiffuse=.38, ksSpecular=.8, ksSpecularEXP=50., fresnelC=.06, fresnelEXP=3.5, fresnelMaxLevel=.6, isAdditive=2., useDetail=1., detailUVMultiplier=24., shadowBiasMult=2., sunSpecular=8., sunSpecularEXP=1200.))
    for k, (c, nk, tile, q, mot) in NM.items(): mat('Nova_'+k, 'ksPerPixelNM', dict(txDiffuse='M_'+k+'.dds', txNormal=(nk or 'flat')+'_nm.dds'), lit(*q))
    for k, (f, al, q) in PIC.items(): mat('Nova_'+k, 'ksPerPixel', dict(txDiffuse='T_'+k+'.dds'), dict(ksAmbient=q[0], ksDiffuse=q[1], ksSpecular=q[2], ksSpecularEXP=q[3]))
    for f in sorted(os.listdir(W+'/tex')):
        if f.startswith('T_ic_'): mat('Nova_'+f[2:-4], 'ksPerPixel', dict(txDiffuse=f), dict(ksAmbient=.34, ksDiffuse=.34, ksSpecular=.05, ksSpecularEXP=10), blend=1)
    mm = lambda n, d, mp, q, add=1., nm_='flat_nm.dds', **k: mat(n, 'ksPerPixelMultiMap', dict(txDiffuse=d, txMaps=mp, txNormal=nm_), dict(lit(*q), isAdditive=add, sunSpecular=0., sunSpecularEXP=0.), **k)
    mm('Nova_parts', 'palette.dds', 'palette_maps.dds', (.32, .28, .35, 120, .34, 2., .85)); mm('Nova_alloy', 'alloy.dds', 'alloy_maps.dds', (.26, .24, .55, 60, .30, 1.8, .80)); mm('Nova_alloy_dark', 'alloy_dark.dds', 'alloy_maps.dds', (.30, .28, .6, 30, .06, 2.6, .30))
    mat('Tyre', 'ksTyres', dict(txDiffuse='tyre.dds', txDirty='tyre_dirt.dds', txBlur='tyre.dds'), dict(ksAmbient=.32, ksDiffuse=.26, ksSpecular=.02, ksSpecularEXP=8., fresnelMaxLevel=.05))
    g = lambda n, t, a, d, s, e, c, q, m, **k: mat(n, 'ksPerPixelReflection', dict(txDiffuse=t), lit(a, d, s, e, c, q, m), blend=1, **k)
    g('Glass_side', 'glass_side.dds', .12, .12, 4., 500, .10, 2.8, .65); g('Glass_screen', 'glass_screen.dds', .12, .12, 4., 500, .10, 2.8, .65); g('Glass_roof', 'glass_roof.dds', .12, .12, 4., 500, .12, 2.8, .75); g('Glass_dial', 'glass_dial.dds', .05, .05, .6, 300, .02, 3., .22); g('Glass_lamp', 'glass_lamp.dds', .15, .15, 1.5, 500, .08, 2.8, .60)
    mat('Glass_screen_in', 'ksWindscreen', dict(txDiffuse='glass_screen_in.dds'), dict(ksAmbient=.40, ksDiffuse=.40, ksSpecular=.6, ksSpecularEXP=10.), blend=1); g('Glass_side_in', 'glass_side_in.dds', .25, .25, .4, 20, .02, 4., .16)
    lens = lambda n, t, nm_='prism_nm.dds': mm(n, t, 'white.dds', (.36, .28, .10, 40, .04, 3., .28), 1., nm_)
    for n in ('Lamp_tail_L', 'Lamp_tail_R', 'Lamp_reflex'): lens(n, 'L_red.dds' if n != 'Lamp_reflex' else 'L_reflex.dds')
    lens('Lamp_rep_L', 'L_amber.dds'); lens('Lamp_rep_R', 'L_amber.dds')
    for n, t in (('red', 'L_red'), ('reflex', 'L_reflex'), ('amber', 'L_amber'), ('orange', 'L_orange'), ('clear', 'L_clear')): lens('Dead_'+n, t+'.dds')
    mat('Crack', 'ksPerPixel', dict(txDiffuse='crack.dds'), dict(ksAmbient=.55, ksDiffuse=.55, ksSpecular=.3, ksSpecularEXP=40), blend=1); mat('Crack2', 'ksPerPixel', dict(txDiffuse='crack2.dds'), dict(ksAmbient=.55, ksDiffuse=.55, ksSpecular=.3, ksSpecularEXP=40), blend=1); mat('Shards', 'ksPerPixelReflection', dict(txDiffuse='shards.dds'), lit(.35, .35, 2., 200, .12, 2.6, .6), blend=1)
    lens('Lamp_ind_L', 'L_amber.dds'); lens('Lamp_ind_R', 'L_amber.dds'); lens('Lamp_find_L', 'L_orange.dds'); lens('Lamp_find_R', 'L_orange.dds'); lens('Lamp_reverse', 'L_clear.dds')
    [(mm('Lamp_head_'+q, 'L_chrome.dds', 'white.dds', (.30, .22, 1.2, 160, .45, 1.4, .95)), mm('Lamp_bulb_'+q, 'L_bulb.dds', 'white.dds', (.5, .4, .8, 100, .1, 2., .5))) for q in 'LR']; mm('Dead_chrome', 'L_chrome.dds', 'white.dds', (.20, .16, .6, 80, .25, 1.6, .6)); mat('Lamp_flute', 'ksPerPixelReflection', dict(txDiffuse='L_flute.dds'), lit(.30, .30, 1.2, 120, .06, 2.4, .35), blend=1); mm('Lamp_bowl', 'L_chrome.dds', 'white.dds', (.26, .20, .8, 90, .30, 1.6, .7))
    mat('Mirror', 'ksPerPixelReflection', dict(txDiffuse='mirror.dds'), lit(.4, .4, 0., 1, .5, 1., .9))
    mat('Dials', 'ksPerPixel', dict(txDiffuse='T_gauges.dds'), dict(ksAmbient=.34, ksDiffuse=.32, ksSpecular=.04, ksSpecularEXP=20)); mat('Clock', 'ksPerPixel', dict(txDiffuse='T_clock.dds'), dict(ksAmbient=.34, ksDiffuse=.32, ksSpecular=.04, ksSpecularEXP=20)); mat('Needle', 'ksPerPixel', dict(txDiffuse='palette.dds'), dict(ksAmbient=.42, ksDiffuse=.36, ksSpecular=.05, ksSpecularEXP=20))
    mat('Radio', 'ksPerPixel', dict(txDiffuse='T_radio.dds'), dict(ksAmbient=.32, ksDiffuse=.30, ksSpecular=.2, ksSpecularEXP=40))
# ---------------------------------------------------------------- where everything belongs
CAB = {'CabinTrim', 'Column', 'Console', 'DashCentre', 'DashShelf', 'Dashboard', 'Headliner', 'Pedals', 'RearBelts', 'RearBench', 'Seat_L', 'Seat_R', 'BootTrim'}
BAY = {'AirIntake', 'Battery', 'Bottles', 'BulkheadParts', 'CamCover', 'Cooling', 'CylinderHead', 'Distributor', 'EngineBay', 'EngineBlock', 'ExhaustManifold', 'FuelRail', 'IgnitionLeads', 'IntakePlenum', 'PlenumDuct', 'SteeringRack', 'Suspension', 'ExhaustTank'}
PV = {'PIVOT_door_L': 'DOOR_L', 'PIVOT_door_R': 'DOOR_R', 'PIVOT_bonnet': 'BONNET', 'PIVOT_boot': 'TAILGATE', 'PIVOT_shelf': 'SHELF', 'PIVOT_steering': 'STEER_HR'}
COR = {'FL': 'LF', 'FR': 'RF', 'RL': 'LR', 'RR': 'RR'}; T_ = math.radians(28.3)
def xyz(p, x=(1, 0, 0), y=(0, 0, 1)):
    """row-form game matrix from a Blender position and the Blender directions of its x and y axes"""
    x, y = unit(np.array(x, float)), unit(np.array(y, float)); z = np.cross(x, y); m = np.eye(4); m[0, :3], m[1, :3], m[2, :3], m[3, :3] = ac(x), ac(y), ac(z), ac(np.array(p, float)); 
    if np.linalg.det(m[:3, :3]) < 0: m[2, :3] *= -1
    return m
class Model:
    def __init__(s, f):
        d = {k: v for k, v in np.load(f).items()}; g = np.isfinite(d['N']).all((1, 2)) & (np.linalg.norm(np.cross(d['V'][d['T'][:, 1]]-d['V'][d['T'][:, 0]], d['V'][d['T'][:, 2]]-d['V'][d['T'][:, 0]]), axis=1) > 1e-13); d.update({k: d[k][g] for k in d if k != 'V'}); s.V, s.N, s.UV, s.T, s.M, s.O = (d[k] for k in ('V', 'N', 'UV', 'T', 'M', 'O')); (~g).sum() and print('dropped', (~g).sum(), 'empty triangles'); s.P = s.V[s.T]; s.C = s.P.mean(1); s.FN = unit(np.cross(s.P[:, 1]-s.P[:, 0], s.P[:, 2]-s.P[:, 0])); s.mn = np.array(MN)[s.M]; s.on = np.array(ON)[s.O]; s.AO = d.get('AO'); w = (s.N*s.FN[:, None]).sum(-1) < .08; s.N = s.N.copy(); s.N[w] = np.repeat(s.FN[:, None], 3, 1)[w]; w.any() and print('shading turned to match the face on', int(w.any(1).sum()), 'triangles')
        s.node = np.array([PV.get(J['parent'][o], 'BODY') for o in ON], object)[s.O]; s.mat = np.full(len(s.T), '', object); s.uv = s.UV.astype('f').copy(); s.tan = np.zeros_like(s.N); s.name = np.full(len(s.T), '', object)
def loose(T, sel):
    """which connected piece each selected triangle belongs to"""
    t = T[sel]; u, f = np.unique(t.ravel(), return_inverse=True); f = f.reshape(-1, 3); p = np.arange(len(u))
    while True:
        a = p[f].min(1); q = p.copy(); [np.minimum.at(q, f[:, c], a) for c in range(3)]; q = q[q]
        if (q == p).all(): return p[f[:, 0]]
        p = q
SKIN = 780/4096                                                                              # metres to skin picture: left side, right side, top, then front and rear
def skin_uv(P, n):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; ax = np.argmax(np.abs(n)*np.array([1., 1.02, 1.]), 1); L = (ax == 0) & (n[:, 0] > 0); R_ = (ax == 0) & ~L; U = ax == 2; F = (ax == 1) & (n[:, 1] < 0); B_ = (ax == 1) & ~F; u, v = np.zeros_like(x), np.zeros_like(x); k = SKIN; h = 1.42
    for m, a, b in ((L, (y+1.86), h-z), (R_, (1.86-y), 1.22+h-z-.2*0), (U, (y+1.86), 2.44+.83+x), (F, (.85-x), 4.12+h-z), (B_, (2.60+x), 4.12+h-z)): u[m] = a[m]*k; v[m] = b[m]*k
    return np.stack([u, 1-v], -1)
def box_uv(P, n, tile):
    ax = np.argmax(np.abs(n), 1); ia = np.array([1, 0, 0])[ax]; ib = np.array([2, 2, 1])[ax]; r = np.arange(len(P)); u = np.stack([P[r, :, ia], P[r, :, ib]], -1)/tile; t = np.zeros((len(P), 3)); t[r, ia] = 1; return u, t
def assign(m):
    on, mn, C = m.on, m.mn, m.C; nd, mt, nm_ = m.node, m.mat, m.name
    nd[np.isin(on, list(CAB))] = 'COCKPIT_HR'; nd[np.isin(on, list(BAY))] = 'ENGINE'; nd[(on == 'Floor') & (mn == 'carpet')] = 'COCKPIT_HR'
    nd[on == 'BootTrim'] = 'BOOTTRIM'
    for s in 'LR': nd[on == 'DoorCard_'+s] = 'INT_DOOR_'+s
    for k, c in COR.items(): w = np.isin(on, ['Rim_'+k]); nd[w] = 'RIM_'+c; nd[on == 'Tyre_'+k] = 'TYRE_'+c; b = on == 'Brake_'+k; nd[b] = 'DISC_'+c; nd[b & (mn == 'cast_dark')] = 'SUSP_'+c
    for o, n in (('GasStrut_cyl', 'STRUT_CYL'), ('GasStrut_rod', 'STRUT_ROD'), ('PropRod', 'PROP_ROD'), ('ShelfCord_L', 'CORD_L'), ('ShelfCord_R', 'CORD_R'), ('WiperRear', 'WIPER_REAR')): nd[on == o] = n
    w = np.flatnonzero(on == 'WipersFront')
    if len(w):
        lb = loose(m.T, w); cx = {}
        for l in np.unique(lb): p = m.P[w[lb == l]].reshape(-1, 3); cx[l] = (p.min(0), p.max(0))
        r2 = sorted(w[lb == l].min() for l in cx if (lb == l).sum() > 400 and mn[w[lb == l][0]] == 'rubber'); cut = r2[1] if len(r2) > 1 else None      # the parts come wiper by wiper: driver's side first
        for l, (a, b) in cx.items():
            i = w[lb == l]; c = (a+b)/2
            if (b-a).max() < .03 and c[1] < -.77 and (abs(c[0]+.27) < .012 or abs(c[0]-.158) < .012): continue                                      # washer jets stay on the body
            nd[i] = 'WIPER_R' if (c[0] < -.42 if cut is None else (i.min() < cut or c[0] < -.42)) else 'WIPER_L'
    for o in ('BumperFront', 'ChinSpoiler', 'PlateFront'): nd[on == o] = 'FRONT_BUMPER'
    for o in ('BumperRear', 'ValanceRear'): nd[on == o] = 'REAR_BUMPER'
    for s in 'LR': nd[on == 'Mirror_'+s] = 'DMIRROR_'+s; nd[(on == 'TailLamp_'+s) & np.isin(mn, ['lo_red', 'li_red', 'li_refl', 'lo_amber', 'li_amber', 'lo_clear', 'li_clear'])] = 'LAMP_R'+s
    q = (on == 'LampsFront') & np.isin(mn, ['lens', 'refl', 'lamp_warm', 'chrome', 'li_orange', 'lo_orange']); nd[q & (C[:, 0] > 0)] = 'LAMP_FL'; nd[q & (C[:, 0] < 0)] = 'LAMP_FR'
    q = np.isin(on, ['Quarter_L', 'Quarter_R']) & (mn == 'glass'); nd[q & (C[:, 0] > 0)] = 'QGLASS_L'; nd[q & (C[:, 0] < 0)] = 'QGLASS_R'
    # materials
    for k in NM: mt[mn == k] = 'Nova_'+k
    for k in PIC: mt[mn == k] = 'Nova_'+k
    for k in PAL: mt[mn == k] = 'Nova_parts'
    for k in MN:
        if k.startswith('ic_'): mt[mn == k] = 'Nova_'+k
    for a, b in dict(paint='Paint', alloy='Nova_alloy', alloy_dark='Nova_alloy_dark', tyre='Tyre', glass='Glass_side', glass_ws='Glass_screen', glass_dark='Glass_roof', glass_clear='Glass_dial', lens='Glass_lamp', refl='Lamp_head', lamp_warm='Lamp_bulb', bowl='Lamp_bowl', gauges='Dials', clock='Clock', needle='Needle', radio='Radio', mirror='Mirror', li_red='Lamp_tail', li_refl='Lamp_reflex', li_clear='Lamp_reverse', lo_red='Glass_lamp', lo_amber='Glass_lamp', lo_orange='Glass_lamp', lo_clear='Glass_lamp').items(): mt[mn == a] = b
    # the painted flange at the top corners of the windscreen pokes through the pillar trim inside; solid trim lies behind it everywhere (traced from both seats), so the inward side goes
    e = (on == 'Roof') & (mn == 'paint') & (np.abs(np.abs(C[:, 0])-.515) < .034) & (np.abs(C[:, 1]+.186) < .032) & (np.abs(C[:, 2]-1.262) < .024) & np.any([(m.FN*(np.array(q)-C)).sum(1) > 0 for q in ((-.27, .2, 1.12), (.3, .2, 1.12), (-.27, .45, 1.2), (.3, .45, 1.2), (0, .9, 1.1))], 0); nd[e] = 'DROP'
    left = C[:, 0] > 0; am = mn == 'li_amber'; mt[am & left] = 'Lamp_ind_L'; mt[am & ~left] = 'Lamp_ind_R'; am = mn == 'li_orange'; mt[am & left] = 'Lamp_find_L'; mt[am & ~left] = 'Lamp_find_R'
    for k in ('Lamp_head', 'Lamp_bulb', 'Lamp_tail'): q = mt == k; mt[q & left] = k+'_L'; mt[q & ~left] = k+'_R'
    q = on == 'Repeaters'; mt[q & (mt == 'Lamp_ind_L')] = 'Lamp_rep_L'; mt[q & (mt == 'Lamp_ind_R')] = 'Lamp_rep_R'
    mt[(mn == 'lamp_warm') & (on != 'LampsFront')] = 'Nova_headliner'                                                          # cabin, boot and bonnet lamps are off: plain ivory covers
    # the coloured prism sheets are the INSIDE faces of the lenses: turn them to face out, they carry the colour and the light
    fl = np.isin(mn, ['li_red', 'li_refl', 'li_clear', 'li_amber', 'li_orange']); f2 = mn == 'lens'
    if f2.any(): w = np.flatnonzero(f2); lb = loose(m.T, w); a = np.array([(m.FN[w]*np.linalg.norm(np.cross(m.P[w, 1]-m.P[w, 0], m.P[w, 2]-m.P[w, 0]), axis=1)[:, None])[lb == l].sum(0)[1] for l in lb if 0] or [0]); inner = np.zeros(len(w), bool)
    if f2.any():
        for l in np.unique(lb):
            q = lb == l; ar = np.cross(m.P[w[q], 1]-m.P[w[q], 0], m.P[w[q], 2]-m.P[w[q], 0]).sum(0)
            if ar[1] > 0: inner[q] = True
        fl[w[inner]] = True; mt[w[inner]] = 'Lamp_flute'
    flip(m, fl)
def flip(m, sel):
    for a in (m.T, m.N, m.UV, m.uv, m.P): a[sel] = a[sel][:, ::-1]
    m.N[sel] *= -1; m.FN[sel] *= -1

def layout(m):
    """texture coordinates and tangents for every triangle"""
    N = m.N; P = m.P; n = m.FN; t = np.zeros_like(N, float); z = m.mat == 'Paint'; m.uv[z] = skin_uv(P[z], n[z]); 
    for k, (c, nk, tile, q, mot) in NM.items():
        w = np.flatnonzero(m.mat == 'Nova_'+k)
        if len(w): m.uv[w], a = box_uv(P[w], n[w], tile); t[w] = a[:, None]
    for mt, tl in (('Nova_alloy', .10), ('Nova_alloy_dark', .10), ('Tyre', .25)): w = np.flatnonzero(m.mat == mt); m.uv[w], a = box_uv(P[w], n[w], tl); t[w] = a[:, None]
    ix = {k: i for i, k in enumerate(PAL)}
    for k, i in ix.items(): w = ((m.mat == 'Nova_parts') | (m.mat == 'Needle')) & (m.mn == k); m.uv[w] = ((i % 16+.5)/16, 1-(i//16+.5)/16)
    w = (np.char.startswith(m.mat.astype(str), 'Lamp_') | np.char.startswith(m.mat.astype(str), 'Dead_')); m.uv[w] = np.stack([P[w][..., 0], P[w][..., 2]], -1)/.028; t[w] = (1, 0, 0); w = m.mat == 'Lamp_flute'; m.uv[w] = np.stack([P[w][..., 0], P[w][..., 2]], -1)/.048
    w = m.mat == 'Glass_screen'; p = P[w]; m.uv[w] = np.stack([p[..., 0]/1.4+.5, np.clip((p[..., 2]+.19*p[..., 0]**2-.92)/.39, .004, .996)], -1); w = m.mat == 'Glass_side'; m.uv[w] = P[w][..., 1:]/.9
    f = np.abs(t).sum(-1) < .5; r = np.where(np.abs(N[..., 2:3]) < .9, np.array([0., 0, 1]), np.array([1., 0, 0])); t[f] = np.cross(r, N)[f]; m.tan = unit(t-N*(t*N).sum(-1, keepdims=True)).astype('f')
def pack(m, sel, piv, off=None):
    """triangles -> [(vertices n x 11, indices, shading)] in the node's own frame, at most 65,535 points each"""
    P, N, U, T = m.P[sel].reshape(-1, 3), m.N[sel].reshape(-1, 3), m.uv[sel].reshape(-1, 2), m.tan[sel].reshape(-1, 3); inv = np.linalg.inv(piv); p = np.c_[ac(P), np.ones(len(P))]@inv; R = inv[:3, :3]; a = np.c_[p[:, :3], unit(ac(N)@R), U[:, 0], -U[:, 1], unit(ac(T)@R)].astype('f'); ao = m.AO[sel].ravel() if m.AO is not None else None
    key = np.c_[m.T[sel].reshape(-1, 1).astype('i8'), np.round(N*200).astype('i8'), np.round(U*4096).astype('i8')]; h = (key*np.array([1, 2654435761, 40503, 2147483647, 6700417, 998244353])).sum(1); out = []
    def go(i):
        h_ = h[i]; u, f, inv_ = np.unique(h_, return_index=True, return_inverse=True)
        if len(u) > 65500: k = len(i)//6*3; go(i[:k]); go(i[k:]); return
        o = np.argsort(f); r = np.empty_like(o); r[o] = np.arange(len(o)); j = i[f[o]]; out.append((a[j], r[inv_.ravel()], None if ao is None else ao[j]))
    go(np.arange(len(h))); return out
def mirror_faces():
    """flat, clean mirror glass cut from the outline of the model's own, with the coordinates the game's mirror picture needs (measured on the abarth500)"""
    out = {}; d = MAIN
    from scipy.spatial import ConvexHull
    for name, o, u0, u1 in (('MIRROR_INT', 'Headliner', .06, .94), ('MIRROR_L', 'Mirror_L', .60, 1.), ('MIRROR_R', 'Mirror_R', 0., .40)):
        w = np.flatnonzero((d.on == o) & (d.mn == 'mirror')); q = d.P[w].reshape(-1, 3); c = q.mean(0); _, _, vt = np.linalg.svd(q-c, full_matrices=False); n = vt[2]; n = n if n[1] > 0 else -n; x = unit(np.cross([0, 0, 1.], n)); y = np.cross(n, x); s = (q-c)@n; lev = s.max(); e = np.c_[(q-c)@x, (q-c)@y]; h = e[ConvexHull(np.unique(e.round(6), axis=0)).vertices] if 0 else (lambda uq: uq[ConvexHull(uq).vertices])(np.unique(e.round(6), axis=0))
        p = c+n*(lev+.0004)+h[:, :1]*x+h[:, 1:]*y; g = ac(p); r = (g[:, 0]-g[:, 0].min())/np.ptp(g[:, 0]); v = np.c_[g, np.tile(ac(n), (len(p), 1)), u0+(u1-u0)*r, -(g[:, 1]-g[:, 1].min())/np.ptp(g[:, 1]), np.tile(ac(unit(np.cross([0, 0, 1.], n))), (len(p), 1))]
        k = len(p); f = np.array([[0, i, i+1] for i in range(1, k-1)]); a, b, c_ = v[f[0], :3]; f = f if np.cross(b-a, c_-a)@v[0, 3:6] > 0 else f[:, ::-1]; out[name] = (v, f); print('mirror', name, 'size', np.ptp(h, axis=0).round(3), 'facing', n.round(3))
    return out
TRANS = lambda mt: mt.startswith(('Glass', 'Crack', 'Shards')) or mt == 'Lamp_flute' or mt.startswith('Nova_ic_')
def pivots():
    r = J['rest']; pv = {'BODY': np.eye(4), 'ENGINE': np.eye(4), 'COCKPIT_HR': np.eye(4), 'COCKPIT_LR': np.eye(4), 'BOOTTRIM': np.eye(4)}
    for k, v in PV.items(): pv[v] = mac(r[k])
    I4 = lambda x, y, z: xyz((x, y, z)); pv['FRONT_BUMPER'], pv['REAR_BUMPER'] = I4(0, -1.45, .60), I4(0, 1.50, .55)
    for n in ('LAMP_FL', 'LAMP_FR', 'LAMP_RL', 'LAMP_RR', 'LAMPX_FL', 'LAMPX_FR', 'LAMPX_RL', 'LAMPX_RR', 'QGLASS_L', 'QGLASS_R', 'SHARD_QL', 'SHARD_QR', 'CRACK_L', 'CRACK_R', 'CRACK_ALL', 'DMG_SENSOR'): pv[n] = np.eye(4)
    pv['SHARD_T'] = pv['TAILGATE']; pv['SHARD_DL'], pv['SHARD_DR'] = pv['DOOR_L'], pv['DOOR_R']; pv['DMIRROR_L'], pv['DMIRROR_R'] = I4(.70, -.43, .95), I4(-.70, -.43, .95)
    pv['INT_DOOR_L'], pv['INT_DOOR_R'] = pv['DOOR_L'], pv['DOOR_R']; pv['STEER_HR'] = xyz(np.array(r['PIVOT_steering'])[:3, 3], (1, 0, 0), (0, -math.sin(T_), math.cos(T_)))
    for k, c in COR.items():
        for n in ('WHEEL_', 'SUSP_', 'RIM_', 'TYRE_', 'DISC_', 'RIM_BLUR_'): pv[n+c] = mac(r['PIVOT_wheel_'+k])
    for k, n in (('GasStrut_cyl', 'STRUT_CYL'), ('GasStrut_rod', 'STRUT_ROD'), ('PropRod', 'PROP_ROD'), ('ShelfCord_L', 'CORD_L'), ('ShelfCord_R', 'CORD_R')): pv[n] = mac(J['mesh_rest'][k])
    d = MAIN
    def hub(node, ax, want):
        w = np.flatnonzero(d.on == ('WiperRear' if node == 'WIPER_REAR' else 'WipersFront')); lb = loose(d.T, w); h = [(np.ptp(d.P[w[lb == l]].reshape(-1, 3), axis=0).max(), d.P[w[lb == l]].reshape(-1, 3)) for l in np.unique(lb) if 150 < (lb == l).sum() < 230 and np.ptp(d.P[w[lb == l]].reshape(-1, 3), axis=0).max() < .05]; c = [(q.min(0)+q.max(0))/2 for s, q in h]; c = min(c, key=lambda q: np.linalg.norm(q-np.array(want))); i = [l for l in np.unique(lb) if np.abs(d.P[w[lb == l]].reshape(-1, 3)-c).max() < .024]; d.node[w[np.isin(lb, i)]] = 'TAILGATE' if node == 'WIPER_REAR' else 'BODY'; return c
    pv['WIPER_R'] = xyz(hub('WIPER_R', 0, (-.445, -.765, .92)), (1, 0, 0), (0, 1, .18)); pv['WIPER_L'] = xyz(hub('WIPER_L', 0, (-.012, -.79, .93)), (1, 0, 0), (0, 1, .18)); pv['WIPER_REAR'] = xyz(hub('WIPER_REAR', 0, (-.199, 1.68, .868)), (-1, 0, 0), (0, -.5, .86))
    return pv
def dials(m, pv):
    """each needle gets its own turning point: the hub under it, on the plane of the instrument picture"""
    w = np.flatnonzero((m.on == 'DashCentre') & (m.mn == 'gauges')); q = m.P[w].reshape(-1, 3); u = m.UV[w].reshape(-1, 2); f = [q[np.abs(u-np.array(c)).sum(1).argmin()] for c in ((0, 0), (1, 0), (0, 1))]; X, Y = (f[1]-f[0])/324, (f[2]-f[0])/106; O = f[0]; at = lambda a, b: O+X*(a-66)+Y*(b+56)
    ND = dict(ARROW_SPEED=(151, -3), ARROW_RPM=(324.4, -2.6), ARROW_VOLTS=(215.8, 14.8), ARROW_WATER=(215, -32), ARROW_OIL=(258.4, 15.6), ARROW_FUEL=(260.4, -32.4)); w = np.flatnonzero((m.on == 'DashCentre') & (m.mn == 'needle')); lb = loose(m.T, w); info = {}
    for n, h in ND.items(): pv[n] = xyz(at(*h), -X, Y)
    ck = np.flatnonzero((m.on == 'DashCentre') & (m.mn == 'clock')); cq = m.P[ck].reshape(-1, 3); cu = m.UV[ck].reshape(-1, 2); g = [cq[np.abs(cu-np.array(c)).sum(1).argmin()] for c in ((0, 0), (1, 0), (0, 1))]; cc = (g[1]+g[2])/2; cX, cY = g[1]-g[0], g[2]-g[0]
    for n in ('CLOCK_HOUR', 'CLOCK_MIN'): pv[n] = xyz(cc, -cX, cY)
    for l in np.unique(lb):
        i = w[lb == l]; p = m.P[i].reshape(-1, 3); c = p.mean(0)
        if np.linalg.norm(c-cc) < .03: n = 'CLOCK_HOUR' if np.linalg.norm(np.ptp(p, axis=0)) < .0125 else 'CLOCK_MIN'; O2, ex, ey = cc, unit(cX), unit(cY)
        else: n = min(ND, key=lambda k: np.linalg.norm(at(*ND[k])-c)); O2, ex, ey = at(*ND[n]), unit(X), unit(Y)
        m.node[i] = n; e = np.c_[(p-O2)@ex, (p-O2)@ey]; tip = e[np.linalg.norm(e, axis=1) > np.linalg.norm(e, axis=1).max()*.93].mean(0); info[n] = round(math.degrees(math.atan2(tip[1], tip[0])), 2)
    info['CLOCK_HOUR'], info['CLOCK_MIN'] = 118., 142.; return info
def inner_glass(m):
    """the inside face of every window, 3 mm in: the model has one sheet, seen from outside only"""
    w = np.flatnonzero(np.isin(m.mat, ['Glass_side', 'Glass_screen', 'Glass_roof'])); 
    if not len(w): return
    for a in ('T', 'N', 'UV', 'uv', 'P', 'tan', 'FN', 'M', 'O', 'mn', 'on', 'node', 'mat', 'C')+(('AO',) if m.AO is not None else ()): setattr(m, a, np.concatenate([getattr(m, a), getattr(m, a)[w]]))
    e = np.zeros(len(m.T), bool); e[-len(w):] = True; m.P[e] -= m.N[e]*.003; flip(m, e); mt = m.mat[e]; m.mat[e] = np.where(mt == 'Glass_screen', 'Glass_screen_in', np.where(mt == 'Glass_roof', 'Glass_roof_in', 'Glass_side_in')); nd = m.node[e]; m.node[e] = np.where(nd == 'DOOR_L', 'INT_DOOR_L', np.where(nd == 'DOOR_R', 'INT_DOOR_R', np.where(nd == 'BODY', 'COCKPIT_HR', nd)))   # quarter glass keeps its inside face in its own node, so a broken pane goes as one
def tree(m, pv, lod, mir=None, extra=None):
    """the node tree of one model file"""
    by = {}; ao = []
    order = np.lexsort((m.O, m.mat.astype(str), m.node.astype(str))); nd, mt = m.node[order], m.mat[order]; cut = np.flatnonzero(np.r_[True, (nd[1:] != nd[:-1]) | (mt[1:] != mt[:-1])]); used = set()
    for a, b in zip(cut, np.r_[cut[1:], len(order)]):
        n, k = nd[a], mt[a]
        if not k or n == 'DROP' or k == 'Mirror': continue
        nm_ = {'Lamp_head_L': 'LIGHT_HEAD_L', 'Lamp_head_R': 'LIGHT_HEAD_R', 'Lamp_bulb_L': 'LIGHT_BULB_L', 'Lamp_bulb_R': 'LIGHT_BULB_R', 'Lamp_tail_L': 'LIGHT_TAIL_L', 'Lamp_tail_R': 'LIGHT_TAIL_R', 'Lamp_rep_L': 'LIGHT_REP_L', 'Lamp_rep_R': 'LIGHT_REP_R', 'Lamp_reverse': 'LIGHT_REVERSE', 'Lamp_ind_L': 'LIGHT_IND_L', 'Lamp_ind_R': 'LIGHT_IND_R', 'Lamp_find_L': 'LIGHT_FIND_L', 'Lamp_find_R': 'LIGHT_FIND_R', 'Dials': 'LIGHT_DIALS', 'Clock': 'LIGHT_CLOCK'}.get(k if n not in ('COCKPIT_LR', 'CABIN_FAR') else '', n+'_'+k.replace('Nova_', '').replace('_far', ''))
        for i, (v, f, s) in enumerate(pack(m, order[a:b], pv[n])):
            q = nm_+('' if i == 0 else '_SUB%d' % i); tr = TRANS(k); by.setdefault(n, []).append(kn5w.mesh(q, v, f, k, cast=0 if tr or n.startswith(('ARROW', 'CLOCK')) else 1, transp=int(tr))); used.add(k)
            if s is not None: ao.append((q, by[n][-1], pv[n], s))
    for n in by:
        if n.startswith(HIDDEN): [q.update(f=(0, 0, q['f'][2])) for q in by[n]]
        if n == 'DMG_SENSOR': [q.update(big=1) for q in by[n]]
    for n, (v, f) in (mir or {}).items(): h = {'MIRROR_INT': 'COCKPIT_HR', 'MIRROR_L': 'DMIRROR_L', 'MIRROR_R': 'DMIRROR_R'}[n]; i = np.linalg.inv(pv[h]); v = v.copy(); v[:, :3] = (np.c_[v[:, :3], np.ones(len(v))]@i)[:, :3]; by.setdefault(h, []).append(kn5w.mesh(n, v, f, 'Mirror', cast=0)); used.add('Mirror')
    g = lambda n, *kids, par=np.eye(4): kn5w.node(n, pv[n]@np.linalg.inv(par), by.get(n, [])+[k for k in kids if k]); has = lambda n: n in by; I = np.eye(4); kids = []
    if lod == 'LR': return kn5w.node('LR', I, [g('COCKPIT_LR', *[g(n) for n in ('STEER_LR', 'LR_DOOR_L', 'LR_DOOR_R') if has(n)])]), used, ao
    for c in COR.values():
        w = pv['WHEEL_'+c]; kids += [kn5w.node('WHEEL_'+c, w, [g('TYRE_'+c, par=w), g('RIM_'+c, par=w)]+([g('RIM_BLUR_'+c, par=w)] if has('RIM_BLUR_'+c) else [])+[g('DISC_'+c, par=w)]), g('SUSP_'+c)]
    kids += [g('BODY'), g('ENGINE') if has('ENGINE') else None, kn5w.node('MOTORHOOD', pv['BONNET'], [g('BONNET', par=pv['BONNET'])]), kn5w.node('REAR_HOOD', pv['TAILGATE'], [g('TAILGATE', g('WIPER_REAR', par=pv['TAILGATE']) if has('WIPER_REAR') else None, g('SHARD_T', par=pv['TAILGATE']) if has('SHARD_T') else None, par=pv['TAILGATE'])]), *[g('DOOR_'+s, g('DMIRROR_'+s, par=pv['DOOR_'+s]) if has('DMIRROR_'+s) else None, *[g(n, par=pv['DOOR_'+s]) for n in ('SHARD_D'+s,) if has(n)]) for s in 'LR']]+[g(n) for n in ('FRONT_BUMPER', 'REAR_BUMPER', 'LAMP_FL', 'LAMP_FR', 'LAMP_RL', 'LAMP_RR', 'LAMPX_FL', 'LAMPX_FR', 'LAMPX_RL', 'LAMPX_RR', 'QGLASS_L', 'QGLASS_R', 'SHARD_QL', 'SHARD_QR', 'CRACK_L', 'CRACK_R', 'CRACK_ALL', 'DMG_SENSOR', 'WIPER_L', 'WIPER_R', 'STRUT_CYL', 'STRUT_ROD', 'PROP_ROD', 'SHELF', 'CORD_L', 'CORD_R') if has(n)]
    if has('COCKPIT_HR'): kids.append(g('COCKPIT_HR', *[g(n) for n in ['STEER_HR', 'INT_DOOR_L', 'INT_DOOR_R', 'BOOTTRIM']+sorted(k for k in by if k.startswith(('ARROW', 'CLOCK')))]))
    if has('CABIN_FAR'): kids.append(g('CABIN_FAR'))
    if extra: kids += extra
    return kn5w.node(ID+'.fbx', I, [k for k in kids if k]), used, ao
def vao(path, ao):
    import zipfile, struct; b = bytearray()
    for q, me, pv_, s in ao:
        if me['mat'].startswith(('Glass', 'Lamp_flute', 'Mirror', 'Crack', 'Shards')): continue
        k_ = q.startswith(('COCKPIT', 'STEER', 'INT_DOOR', 'LR_DOOR', 'BOOTTRIM')); a = np.clip((np.clip(s, 0, 1)**(.62 if k_ else .72))*(.86 if k_ else .95)+(.14 if k_ else .05), 0, 1)
        for c in (1, 3): b += kn5w.s_(q)+struct.pack('<i3fi', c, *me['v'][0, :3], len(a))+np.round(a*255).astype('u1').tobytes()
    ini = '[SPLIT_AO]\nCOCKPIT_HR=COCKPIT_HR\nSTEERING_WHEEL_NODES=STEER_HR\n'
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('Patch_v4.data', bytes(b)); z.writestr('Config.ini', ini)
def textures(used):
    t = {}
    for k in sorted(used):
        for _, _, f in MATS[k]['samplers']: t[f] = open(W+'/tex/'+f, 'rb').read()
    return dict(sorted(t.items()))
def animations(pv):
    rl = lambda M, par=np.eye(4): M@np.linalg.inv(par); q = J['seq']; two = lambda n, a, b: {a: [mac(M) for M in q[n][b]]}
    for s in 'LR': k = 'door_'+s.lower(); t = two(k, 'DOOR_'+s, 'PIVOT_door_'+s); t['INT_DOOR_'+s] = t['LR_DOOR_'+s] = t['DOOR_'+s]; kn5w.ksanim(CAR+'/animations/car_door_%s.ksanim' % s, t)
    t = {'BONNET': [mac(M)@np.linalg.inv(pv['BONNET']) for M in q['bonnet']['PIVOT_bonnet']]}; t.update(two('bonnet', 'PROP_ROD', 'PropRod')); kn5w.ksanim(CAR+'/animations/car_hood.ksanim', t)
    t = {'TAILGATE': [mac(M)@np.linalg.inv(pv['TAILGATE']) for M in q['boot']['PIVOT_boot']]}; [t.update(two('boot', a, b)) for a, b in (('SHELF', 'PIVOT_shelf'), ('STRUT_CYL', 'GasStrut_cyl'), ('STRUT_ROD', 'GasStrut_rod'), ('CORD_L', 'ShelfCord_L'), ('CORD_R', 'ShelfCord_R'))]; kn5w.ksanim(CAR+'/animations/car_trunk.ksanim', t)
def wipers(pv):
    """one solid piece each: swing about the spindle, plus the small tilt of the sprung arm that keeps the rubber on the curved glass. Stops short of the glass edge"""
    from scipy.optimize import least_squares; d = MAIN; t = {}
    def rot(a, x): a = a/np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3)+math.sin(x)*K+(1-math.cos(x))*K@K
    for grp, glass, lim in ((('WIPER_R', 'WIPER_L'), 'Glass_screen', 95), (('WIPER_REAR',), None, 120)):
        s = (d.mat == 'Glass_screen') if glass else ((d.mat == 'Glass_side') & (d.node == 'TAILGATE')); G = d.P[s].reshape(-1, 3); c = G.mean(0); _, _, vt = np.linalg.svd(G[::7]-c, full_matrices=False); vt[2] *= np.sign(vt[2]@np.array([0, -.5, 1.] if glass else [0, .7, .7])); L = (G-c)@vt.T; pw = [(i, j) for i in range(7) for j in range(7-i)]; F = lambda q: np.stack([q[:, 0]**i*q[:, 1]**j for i, j in pw], 1); co = np.linalg.lstsq(F(L), L[:, 2], rcond=None)[0]; res = np.abs(F(L)@co-L[:, 2]).max(); gap = lambda p: (lambda q: q[:, 2]-F(q)@co)((p-c)@vt.T); zz = np.linspace(G[:, 2].min()+.01, G[:, 2].max()-.01, 24); hw = [np.abs(G[np.abs(G[:, 2]-z) < .02][:, 0]).max() for z in zz]; edge = lambda p: float((np.interp(p[:, 2], zz, hw)-np.abs(p[:, 0])).min()); W_ = {}
        for n in grp:
            m = pv[n]; o = A3.T@m[3, :3]; w = d.node == n; mid = d.P[w & (d.mn == 'rubber')].reshape(-1, 3).mean(0); R = np.unique(d.P[w & (d.mn == 'rubber')].reshape(-1, 3).round(5), axis=0); g0 = gap(R); lip = R[g0 < np.percentile(g0, 1)+.0015]; g0 = gap(lip)
            def side(ax): return 1 if np.cross(ax, lip.mean(0)-o)[2] > 0 else -1
            def free(v): a_ = vt[2]+v[0]*vt[0]+v[1]*vt[1]; a_ = a_/np.linalg.norm(a_); s_ = side(a_); return np.concatenate([gap((lip-o)@rot(a_, s_*math.radians(q)).T+o)-g0 for q in np.linspace(8, lim, 9)])
            v = least_squares(free, [0, 0], bounds=([-.6, -.6], [.6, .6])).x; ax = vt[2]+v[0]*vt[0]+v[1]*vt[1]; ax = ax/np.linalg.norm(ax); u0 = lip.mean(0)-o; u0 -= (u0@ax)*ax; u0 /= np.linalg.norm(u0); up = np.cross(ax, u0); sg = 1 if (up@np.array([0, 0, 1.])) > 0 else -1
            def pose(th, o=o, ax=ax, u0=u0, sg=sg, lip=lip, g0=g0, gap=gap, edge=edge): B = rot(ax, sg*math.radians(th)); u = B@u0; w0 = np.cross(ax, u); P = (lip-o)@B.T; f = lambda q: gap((P@rot(w0, q[0]).T@rot(u, q[1]).T)+o)-g0; r = least_squares(f, [0, 0], bounds=([-.25, -.25], [.25, .25])); X = rot(u, r.x[1])@rot(w0, r.x[0])@B; return X, f(r.x), edge((lip[[lip[:, 0].argmin(), lip[:, 0].argmax()]]-o)@X.T+o), np.degrees(r.x)
            W_[n] = (o, pose)
        S = lim
        while S > 40 and any(min(W_[n][1](S*k)[2] for k in (.75, .9, 1.)) < .048 for n in grp): S -= 2.5
        for n in grp:
            o, pose = W_[n]; fr = []; worst = 0; tl = []
            for f in range(100): X, e, _, a = pose(S*(1-math.cos(2*math.pi*f/99))/2); worst = max(worst, np.abs(e).max()); tl.append(a); M = np.eye(4); M[:3, :3] = X; M[:3, 3] = o-X@o; par = np.linalg.inv(pv['TAILGATE']) if n == 'WIPER_REAR' else np.eye(4); fr.append(pv[n]@mac(M)@par)
            t[n] = fr; print(n, 'sweeps %.1f degrees, rubber stays within %.1f mm of its resting gap, glass fit %.2f mm, arm tilt %.1f..%.1f' % (S, worst*1000, res*1000, np.array(tl)[:, 0].min(), np.array(tl)[:, 0].max()))
    kn5w.ksanim(CAR+'/animations/car_wiper.ksanim', t)
def append(m, P, N, node, mat, uv, on='Damage', ao=.9):
    """add made-up triangles (n x 3 x 3) to the model"""
    n = len(P); z = dict(T=np.arange(n*3).reshape(-1, 3)+int(m.T.max())+1, N=N.astype('f'), UV=uv.astype('f'), uv=uv.astype('f'), P=P.astype('f'), FN=unit(np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0])), M=np.zeros(n, 'i'), O=np.full(n, 9999, 'i'), mn=np.full(n, 'damage'), on=np.full(n, on), node=np.full(n, node, object), mat=np.full(n, mat, object), C=P.mean(1), AO=np.full((n, 3), ao, 'f')); r = np.where(np.abs(N[..., 2:3]) < .9, np.array([0., 0, 1]), np.array([1., 0, 0])); z['tan'] = unit(np.cross(r, N)).astype('f')
    for a, v in z.items():
        if a == 'AO' and m.AO is None: continue
        setattr(m, a, np.concatenate([getattr(m, a), v]))
def broken(m):
    """smashed lamps, shards left in the window frames, cracked windscreen: all hidden until the damage script shows them"""
    R = np.random.default_rng(7); lod = np.load(W+'/lod_B.npz'); lm = np.array(MN)[lod['M']]
    # lamps: a dull reflector without its lens, jagged pieces of lens left round the edge
    for s, sx in (('L', 1), ('R', -1)):
        T, V = lod['T'], lod['V']; q = (lm == 'refl') & (np.sign(V[T].mean(1)[:, 0]) == sx); P = V[T[q]].astype(float); append(m, P, lod['N'][q], 'LAMPX_F'+s, 'Dead_chrome', P[..., [0, 2]]/.028, ao=.55)
        for src, node, keep in (('LAMP_F'+s, 'LAMPX_F'+s, .34), ('LAMP_R'+s, 'LAMPX_R'+s, .42)):
            for mt, dead in (('Glass_lamp', None), ('Lamp_flute', 'Lamp_flute'), ('Lamp_find_'+s, 'Dead_orange'), ('Lamp_ind_'+s, 'Dead_amber'), ('Lamp_tail_'+s, 'Dead_red'), ('Lamp_reflex', 'Dead_reflex'), ('Lamp_reverse', 'Dead_clear')):
                if dead is None: continue
                w = np.flatnonzero((m.node == src) & (m.mat == mt)); 
                if not len(w): continue
                P = m.P[w].astype(float); c = P.mean(1); xz = c[:, [0, 2]]; lo, hi = xz.min(0), xz.max(0); k = R.random((46, 2))*(hi-lo)+lo; cell = np.argmin(((xz[:, None]-k[None])**2).sum(-1), 1); edge = np.minimum(k-lo, hi-k).min(1)/(hi-lo).min(); stay = R.random(46) < np.clip(keep+.55-2.6*edge, .04, .95); g = stay[cell]; append(m, P[g], m.N[w][g], node, dead, m.uv[w][g])
    # panes: what is left in the rubber after toughened glass has gone
    for src, node in (('DOOR_L', 'SHARD_DL'), ('DOOR_R', 'SHARD_DR'), ('QGLASS_L', 'SHARD_QL'), ('QGLASS_R', 'SHARD_QR'), ('TAILGATE', 'SHARD_T')):
        w = np.flatnonzero((m.node == src) & (m.mat == 'Glass_side')); P = m.P[w].astype(float); k, i = np.unique(P.reshape(-1, 3).round(4), axis=0, return_inverse=True); f = i.reshape(-1, 3); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); key = np.sort(e, 1); _, first, cnt = np.unique(key, axis=0, return_index=True, return_counts=True); e = e[first[cnt == 1]]; ctr = k.mean(0); nrm = unit(m.N[w].reshape(-1, 3).mean(0)); tr = []
        for a, b_ in e:
            A, B_ = k[a], k[b_]; L = np.linalg.norm(B_-A); n = max(1, int(L/.022))
            for j in range(n):
                if R.random() < .45: continue
                p, q = A+(B_-A)*j/n, A+(B_-A)*(j+1)/n; d = unit(ctr-(p+q)/2); tr.append([p, q, (p+q)/2+d*R.gamma(2.2, .011)+(q-p)*R.normal(0, .5)])
        if tr: t = np.array(tr); n = np.tile(nrm, (len(t), 3, 1)); fl = (np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])@nrm) < 0; t[fl] = t[fl][:, ::-1]; uv = t[..., [1, 2]]/.3; append(m, t, n, node, 'Shards', uv); append(m, t[:, ::-1]-nrm*.002, -n, node, 'Shards', uv[:, ::-1])
    w = np.flatnonzero(m.mat == 'Glass_screen'); P, N = m.P[w].astype(float), m.N[w].astype(float); uv = np.stack([P[..., 0]/1.32+.5, (P[..., 2]-.915)/.40], -1); mu = uv*[-1, 1]+[1, 0]
    for node, mt, u in (('CRACK_R', 'Crack', uv), ('CRACK_L', 'Crack', mu), ('CRACK_ALL', 'Crack2', uv)): append(m, P+N*.0012, N, node, mt, u); append(m, (P-N*.0045)[:, ::-1], -N[:, ::-1], node, mt, u[:, ::-1])
    s = np.array([[[0, .30, .70], [.004, .30, .70], [0, .30, .704]]]); append(m, s, np.tile([0., -1, 0], (1, 3, 1)), 'DMG_SENSOR', 'Nova_black_mat', np.zeros((1, 3, 2)))
def refine(m, L=.045, plate=.028):
    """halve every long edge of the outside panels until none is longer than L: a dent needs points to bend. Edges are judged one by one, so neighbours always match"""
    nodes = ['BODY', 'BONNET', 'TAILGATE', 'DOOR_L', 'DOOR_R', 'FRONT_BUMPER', 'REAR_BUMPER', 'BOOTTRIM']; n0 = len(m.T)
    for _ in range(6):
        pl = np.char.find(m.mat.astype(str), 'plate') >= 0; ok = np.isin(m.node, nodes) & (np.isin(m.mat, ['Paint', 'Nova_black_sat', 'Nova_trim', 'Nova_trim_grey', 'Nova_paint_in', 'Nova_dash', 'Nova_dash_dk', 'Nova_dash_lt', 'Nova_under']) | pl); lim = np.where(pl, plate, L)
        w = np.flatnonzero(ok); P = m.P[w]; e = np.stack([np.linalg.norm(P[:, (k+1) % 3]-P[:, k], axis=1) for k in range(3)], 1) > lim[w][:, None]; w = w[e.any(1)]; e = e[e.any(1)]
        if not len(w): break
        T = m.T[w].astype('i8'); E = np.stack([np.stack([T[:, k], T[:, (k+1) % 3]], 1) for k in range(3)], 1); u, inv = np.unique(np.sort(E.reshape(-1, 2), 1), axis=0, return_inverse=True); mid = inv.reshape(-1, 3)+int(m.T.max())+1; A = {}
        for a in ('P', 'N', 'UV', 'uv', 'tan')+(('AO',) if m.AO is not None else ()): v = getattr(m, a)[w]; h = np.stack([(v[:, k]+v[:, (k+1) % 3])/2 for k in range(3)], 1); h = unit(h).astype('f') if a in ('N', 'tan') else h; A[a] = np.concatenate([v, h], 1)
        A['T'] = np.concatenate([T, mid], 1); code = e@np.array([1, 2, 4]); pat = {1: [(0, 3, 2), (3, 1, 2)], 2: [(0, 1, 4), (0, 4, 2)], 4: [(0, 1, 5), (5, 1, 2)], 3: [(3, 1, 4), (0, 3, 4), (0, 4, 2)], 6: [(4, 2, 5), (0, 1, 4), (0, 4, 5)], 5: [(0, 3, 5), (3, 1, 2), (3, 2, 5)], 7: [(0, 3, 5), (3, 1, 4), (5, 4, 2), (3, 4, 5)]}
        src, tri = [], []
        for c, ts in pat.items():
            q = np.flatnonzero(code == c); [(src.append(q), tri.append(np.tile(t, (len(q), 1)))) for t in ts]
        src, tri = np.concatenate(src), np.concatenate(tri); keep = np.ones(len(m.T), bool); keep[w] = False; r = src[:, None]
        for a, v in A.items(): setattr(m, a, np.concatenate([getattr(m, a)[keep], v[r, tri].astype(getattr(m, a).dtype)]))
        for a in ('FN', 'M', 'O', 'mn', 'on', 'node', 'mat'): v = getattr(m, a); setattr(m, a, np.concatenate([v[keep], v[w][src]]))
        m.C = m.P.mean(1)
    print('panels refined for bending: %d more triangles' % (len(m.T)-n0))
def damage_parts(trees, pv):
    """what the crash script may bend: every outside mesh and the engine bay, with its node's place and the box it fills in the car"""
    keep = ('BODY', 'BONNET', 'TAILGATE', 'DOOR_L', 'DOOR_R', 'INT_DOOR_L', 'INT_DOOR_R', 'FRONT_BUMPER', 'REAR_BUMPER', 'ENGINE', 'LAMP_FL', 'LAMP_FR', 'LAMP_RL', 'LAMP_RR', 'LAMPX_FL', 'LAMPX_FR', 'LAMPX_RL', 'LAMPX_RR', 'QGLASS_L', 'QGLASS_R', 'DMIRROR_L', 'DMIRROR_R', 'BOOTTRIM'); L = []
    def go(n, l):
        for k in n['kids']:
            if 'v' in k:
                if n['name'] in keep: o = pv[n['name']][3, :3]; p = k['v'][:, :3]+o; L.append('{ n = "{ %s & lod:%s }", x = %.4f, y = %.4f, z = %.4f, b = { %.2f, %.2f, %.2f, %.2f, %.2f, %.2f }%s%s%s },' % (k['name'], l, *o, *p.min(0), *p.max(0), ', up = true' if n['name'] == 'BONNET' else '', ', deep = true' if n['name'] == 'ENGINE' else '', ', k = %g' % c if (c := 0 if n['name'].startswith('DMIRROR') else .28 if 'BUMPER' in n['name'] else .15 if n['name'].startswith('LAMP') or 'Glass' in k['mat'] else .35 if n['name'] == 'ENGINE' else 1) != 1 else ''))
            else: go(k, l)
    for l, r in trees: go(r, l)
    os.makedirs(CAR+'/extension', exist_ok=True); open(CAR+'/extension/damage_parts.lua', 'w', newline='\n').write('-- made by build.py\nreturn {\n'+'\n'.join(L)+'\n}\n'); print('bendable meshes', len(L))
HIDDEN = ('LAMPX_', 'SHARD_', 'CRACK_')
def far(m, lr=False):
    """a lighter copy: same materials, but the cabin is darker because the far models carry no baked shading"""
    from scipy.spatial import cKDTree
    m.wfix = MAIN; assign(m); w = np.flatnonzero(m.on == 'WipersFront'); q = np.flatnonzero(MAIN.on == 'WipersFront')
    if len(w): m.node[w] = MAIN.node[q][cKDTree(MAIN.P[q].mean(1)).query(m.C[w])[1]]
    if lr: s = np.flatnonzero(np.isin(MAIN.on, list(set(m.on)))); p = MAIN.P[s].reshape(-1, 3); a = MAIN.AO[s].ravel(); k = MAIN.N[s].reshape(-1, 3); dd, i = cKDTree(p).query(m.P.reshape(-1, 3), k=10); wt = np.clip((k[i]*m.N.reshape(-1, 3)[:, None]).sum(-1), 0, 1)**2/(dd+.004)+1e-9; m.AO = ((a[i]*wt).sum(1)/wt.sum(1)).reshape(-1, 3).astype('f')
    c = {'COCKPIT_HR': 'COCKPIT_LR', 'STEER_HR': 'STEER_LR', 'INT_DOOR_L': 'LR_DOOR_L', 'INT_DOOR_R': 'LR_DOOR_R', 'BOOTTRIM': 'DROP'} if lr else {'BOOTTRIM': 'DROP', 'COCKPIT_HR': 'CABIN_FAR', 'STEER_HR': 'CABIN_FAR', 'INT_DOOR_L': 'DOOR_L', 'INT_DOOR_R': 'DOOR_R', 'SHELF': 'CABIN_FAR'}
    cab = np.isin(m.node, ['COCKPIT_HR', 'STEER_HR', 'INT_DOOR_L', 'INT_DOOR_R', 'SHELF', 'BOOTTRIM']); layout(m); m.node = np.array([c.get(n, n) for n in m.node], object)
    if not lr:
        for k in set(m.mat[cab]):
            if not k: continue
            q = dict(MATS[k], name=k+'_far'); q['props'] = [(p, v*(.42 if p == 'ksAmbient' else .8 if p == 'ksDiffuse' else 1)) for p, v in q['props']]; MATS[k+'_far'] = q; m.mat[cab & (m.mat == k)] = k+'_far'
def collider():
    from scipy.spatial import ConvexHull
    s = np.isin(MAIN.on, ['Roof', 'Wing_L', 'Wing_R', 'DoorSkin_L', 'DoorSkin_R', 'Quarter_L', 'Quarter_R', 'BonnetSkin', 'TailgateSkin', 'BumperFront', 'BumperRear', 'Skirts']); p = ac(MAIN.P[s].reshape(-1, 3)); p[:, 1] = np.maximum(p[:, 1], .20); g = np.round(p/.16); _, i = np.unique(g, axis=0, return_index=True); p = p[i]; h = ConvexHull(p); u, f = np.unique(h.simplices.ravel(), return_inverse=True); f = f.reshape(-1, 3); v = p[u]; c = v.mean(0); fl = (np.cross(v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]])*(v[f].mean(1)-c)).sum(1) < 0; f[fl] = f[fl][:, ::-1]; n = unit(v-c); V = np.c_[v, n, np.zeros((len(v), 2)), np.tile([1., 0, 0], (len(v), 1))]
    print('collision hull', kn5w.write(CAR+'/collider.kn5', kn5w.node('collider.fbx', np.eye(4), [kn5w.node('COLLIDER', np.eye(4), [kn5w.mesh('COLLIDER', V, f, 'GL')])]), [dict(name='GL', shader='GL', props=[], samplers=[])], {}), v.min(0).round(2), v.max(0).round(2))
if __name__ == '__main__':
    materials(); MATS['Glass_roof_in'] = dict(MATS['Glass_roof'], name='Glass_roof_in')
    MAIN = Model(W+'/model.npz'); assign(MAIN); pv = pivots(); info = dials(MAIN, pv); mir = mirror_faces(); layout(MAIN); json.dump(info, open(W+'/needles.json', 'w')); collider(); extra, exao, trees = [], [], []
    pv.update(COCKPIT_LR=np.eye(4), CABIN_FAR=np.eye(4), STEER_LR=pv['STEER_HR'], LR_DOOR_L=pv['DOOR_L'], LR_DOOR_R=pv['DOOR_R'])
    for K in ('B', 'C', 'D'):
        if os.path.exists(W+'/lod_%s.npz' % K) and '--main' not in sys.argv: m = Model(W+'/lod_%s.npz' % K); far(m); r, used, _ = tree(m, pv, K, mir if K == 'B' else None); K != 'D' and trees.append((K, r)); print(K, kn5w.write(CAR+'/%s_%s.kn5' % (ID, K), r, [MATS[k] for k in MATS if k in used], {}))
    if os.path.exists(W+'/lod_LR.npz'): m = Model(W+'/lod_LR.npz'); far(m, True); r, ulr, exao = tree(m, pv, 'LR'); extra = [k for k in r['kids'] if k['name'] == 'COCKPIT_LR']; assert extra
    else: ulr = set()
    inner_glass(MAIN); broken(MAIN); refine(MAIN); left = sorted(set(MAIN.mn[MAIN.mat == ''])); assert not left, left
    root, used, ao = tree(MAIN, pv, 0, mir, extra); used |= ulr; damage_parts([('A', root)]+trees, pv); print(ID, kn5w.write(CAR+'/'+ID+'.kn5', root, [MATS[k] for k in MATS if k in used], textures(used))); animations(pv); wipers(pv); MAIN.AO is not None and vao(CAR+'/main_geometry.vao-patch', ao+exao)
