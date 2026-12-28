"""Step 3 (Blender): how much daylight reaches every corner of every triangle (ambient occlusion), baked with Cycles on the graphics card. ao.py -- WORK_FOLDER [file.npz ...]"""
import bpy, sys, numpy as np, time, json
A = sys.argv[sys.argv.index('--')+1:]; W = A[0]; F = A[1:] or ['model.npz']; J = json.load(open(W+'/model.json')); SKIP = {'glass', 'glass_ws', 'glass_dark', 'glass_clear', 'lens', 'needle', 'lo_red', 'lo_amber', 'lo_orange', 'lo_clear'}
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 96; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = .55
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'HIP'; p.get_devices(); [setattr(d, 'use', d.type == 'HIP') for d in p.devices]; sc.cycles.device = 'GPU'
except Exception as e: print('no graphics card bake:', e)
LID = {'PIVOT_door_L', 'PIVOT_door_R', 'PIVOT_bonnet', 'PIVOT_boot', 'PIVOT_shelf'}; lid = np.array([J['parent'][o] in LID and not o.startswith('DoorCard') for o in J['objs']]); cab = np.array([o in {'CabinTrim', 'Column', 'Console', 'DashCentre', 'DashShelf', 'Dashboard', 'Headliner', 'Pedals', 'RearBelts', 'RearBench', 'Seat_L', 'Seat_R', 'SteeringWheel', 'DoorCard_L', 'DoorCard_R'} for o in J['objs']])
def bake(d, use, want, ground, samples):
    """light on the triangles in `use`, as if only those existed"""
    t = time.time(); T, N = d['T'][use], d['N'][use]; u, i = np.unique(T.ravel(), return_inverse=True); n = len(T); sc.cycles.samples = samples
    def make(name, co, idx, no):
        me = bpy.data.meshes.new(name); me.vertices.add(len(co)); me.vertices.foreach_set('co', co.astype('f').ravel()); me.loops.add(n*3); me.loops.foreach_set('vertex_index', idx.astype('i')); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n*3, 3, dtype='i')); me.update(); me.shade_smooth()
        if no is not None: me.normals_split_custom_set(no.reshape(-1, 3))
        me.materials.append(MT); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return me, o
    # the light is sampled a little way in from each corner (corners are often buried in the next part, which drew dark streaks across big triangles)
    P = d['V'][T].astype(float); c = P.mean(1, keepdims=True)-P; l = np.linalg.norm(c, axis=2, keepdims=True); S = P+c*np.where(OUT_[d['O'][use]][:, None, None], .7, np.minimum(.34, .012/np.maximum(l, 1e-9)))+N*.0004
    m0, o0 = make('car', d['V'][u], i, None); me, o = make('samples', S.reshape(-1, 3), np.arange(n*3), N); o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; go = None; me.color_attributes.new('AO', 'FLOAT_COLOR', 'CORNER'); me.color_attributes.active_color = me.color_attributes['AO']
    if ground: g = bpy.data.meshes.new('ground'); g.from_pydata([(-6, -6, -.02), (6, -6, -.02), (6, 6, -.02), (-6, 6, -.02)], [], [(0, 1, 2, 3)]); go = bpy.data.objects.new('ground', g); sc.collection.objects.link(go)
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); a = np.empty(n*12, 'f'); me.color_attributes['AO'].data.foreach_get('color', a); out = np.zeros((len(d['T']), 3), 'f'); out[use] = a.reshape(-1, 3, 4)[..., 0]
    for q, r in ((o, me), (o0, m0)): bpy.data.objects.remove(q); bpy.data.meshes.remove(r)
    go and bpy.data.objects.remove(go); print(want, n, 'triangles %.0f s' % (time.time()-t), flush=True); return out
OUT_ = np.array([o in {'BonnetSkin', 'BumperFront', 'BumperRear', 'ChinSpoiler', 'DoorSkin_L', 'DoorSkin_R', 'Quarter_L', 'Quarter_R', 'Roof', 'Scuttle', 'Skirts', 'TailCorners', 'TailgatePanel', 'TailgateSkin', 'ValanceRear', 'Wing_L', 'Wing_R', 'GrilleFrame', 'Mirror_L', 'Mirror_R', 'DripStrips'} for o in J['objs']])
MT = bpy.data.materials.new('m'); LIT = {'gauges', 'clock', 'radio', 'li_red', 'li_refl', 'li_amber', 'li_orange', 'li_clear'}
for f in F:
    d = dict(np.load(W+'/'+f)); sk = np.array([m in SKIP for m in J['mats']])[d['M']]; L, C = lid[d['O']], cab[d['O']]; k = 40 if len(sk) > 1e6 else 64
    a = bake(d, ~sk, 'shut', 1, k); b = bake(d, ~sk & ~L, 'without doors and lids', 1, k); c = bake(d, ~sk & L, 'doors and lids alone', 0, k)
    q = np.where(C[:, None], np.maximum(a, .12*b), np.where(L[:, None], np.maximum(a, .62*c), np.maximum(a, .58*b))); q[sk] = 1; P = d['V'][d['T']]; ar = np.linalg.norm(np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0]), axis=1)/2; wt = np.repeat(np.clip(ar, 1e-7, 4e-4), 3); key = d['T'].ravel().astype('i8')*8000003+((np.round(d['N'].reshape(-1, 3)*12)+13)*np.array([1, 27, 729])).sum(1).astype('i8'); _, i = np.unique(key, return_inverse=True); mx = np.zeros(i.max()+1); np.maximum.at(mx, i, q.ravel()); q = (np.bincount(i, q.ravel()*wt)/np.bincount(i, wt))[i].reshape(-1, 3); out_ = OUT_[d['O']]; q[out_] = .3*q[out_]+.7*mx[i].reshape(-1, 3)[out_];      # outer skin: brightest sample, so edges tucked under trim do not draw a saw-tooth
    q[np.array([m in LIT for m in J['mats']])[d['M']]] = .85; d['AO'] = q.astype('f'); np.savez(W+'/'+f, **d); print(f, 'done', np.percentile(q, [5, 25, 50, 75, 95]).round(2))
