"""Step 1 (Blender): write the finished model and its opening positions to plain arrays, so the rest of the export needs no Blender.
   blender -b nova_v4.blend --enable-autoexec --python dump.py -- OUT_FOLDER"""
import bpy, sys, json, numpy as np
OUT = sys.argv[sys.argv.index('--')+1]; D = bpy.data.objects; c = D['NOVA_CONTROLS']; vl = bpy.context.view_layer
def ctl(**k):
    for n in ('door_l', 'door_r', 'bonnet', 'boot', 'steer'):
        if c.animation_data: c.animation_data.action = None
        c[n] = float(k.get(n, 0.))
    c.update_tag(); bpy.context.scene.frame_set(bpy.context.scene.frame_current); vl.update()
ctl(); mats, objs, par = [], [], {}; V, N, UV, T, M, O = [], [], [], [], [], []; base = 0
for o in sorted((o for o in D if o.type == 'MESH'), key=lambda o: o.name):
    me = o.data; me.calc_loop_triangles(); nt = len(me.loop_triangles); W = np.array(o.matrix_world); R = np.linalg.inv(W[:3, :3])
    g = lambda col, at, n, t: (lambda a: (col.foreach_get(at, a), a)[1])(np.empty(n, t))
    co = g(me.vertices, 'co', len(me.vertices)*3, 'f').reshape(-1, 3)@W[:3, :3].T+W[:3, 3]; no = g(me.corner_normals, 'vector', len(me.loops)*3, 'f').reshape(-1, 3)@R; no /= np.maximum(np.linalg.norm(no, axis=1, keepdims=True), 1e-9)
    uv = g(me.uv_layers[0].data, 'uv', len(me.loops)*2, 'f').reshape(-1, 2); lp = g(me.loop_triangles, 'loops', nt*3, 'i').reshape(-1, 3); vi = g(me.loop_triangles, 'vertices', nt*3, 'i').reshape(-1, 3); mi = g(me.loop_triangles, 'material_index', nt, 'i')
    ids = []
    for m in me.materials:
        if m.name not in mats: mats.append(m.name)
        ids.append(mats.index(m.name))
    V.append(co.astype('f')); N.append(no[lp].astype('f')); UV.append(uv[lp]); T.append(vi+base); M.append(np.array(ids, 'i')[mi]); O.append(np.full(nt, len(objs), 'i')); objs.append(o.name); par[o.name] = o.parent.name; base += len(co)
np.savez(OUT+'/model.npz', V=np.concatenate(V), N=np.concatenate(N), UV=np.concatenate(UV), T=np.concatenate(T), M=np.concatenate(M), O=np.concatenate(O))
E = [o.name for o in D if o.type == 'EMPTY']; rest = {n: np.array(D[n].matrix_world).tolist() for n in E}; mesh_rest = {n: np.array(D[n].matrix_world).tolist() for n in objs}
S = 48; seq = {}
for k in ('door_l', 'door_r', 'bonnet', 'boot'):
    fr = []
    for i in range(S+1): ctl(**{k: i/S}); dg = bpy.context.evaluated_depsgraph_get(); fr.append({n: np.array(D[n].evaluated_get(dg).matrix_world).tolist() for n in E+[m for m in objs if par[m][:5] in ('STRUT', 'CORD_', 'PROP_')]})
    mv = [n for n in fr[0] if not np.allclose(fr[0][n], fr[-1][n], atol=1e-6)]; seq[k] = {n: [f[n] for f in fr] for n in mv}; print(k, 'moves', mv)
json.dump(dict(mats=mats, objs=objs, parent=par, rest=rest, mesh_rest=mesh_rest, seq=seq), open(OUT+'/model.json', 'w')); print('objects', len(objs), 'triangles', sum(len(t) for t in T), 'verts', base)
