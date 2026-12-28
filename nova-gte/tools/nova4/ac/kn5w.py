"""Write .kn5 models, .ksanim animations and CSP shading patches from plain arrays (no Blender). Coordinates here are already the game's."""
import struct, io, zipfile, numpy as np
s_ = lambda t: struct.pack('<i', len(t.encode()))+t.encode()
def node(name, m=None, kids=()): return dict(name=name, m=np.eye(4) if m is None else np.asarray(m, float), kids=list(kids))                      # m: row form, position in the last row
def mesh(name, v, idx, mat, cast=1, transp=0, layer=0, lod=(0., 0.), vis=1, rend=1): return dict(name=name, v=v, idx=idx, mat=mat, f=(cast, vis, transp), layer=layer, lod=lod, rend=rend)   # v: n x 11 position, normal, uv, tangent
def write(path, root, mats, tex):
    """mats: list of dict(name, shader, blend, at, depth, props [(name, value or 10 numbers)], samplers [(name, slot, picture)]); tex: {name: bytes}"""
    b = bytearray(b'sc6969'+struct.pack('<2i', 6, 781233)+struct.pack('<i', len(tex))); st = dict(meshes=0, verts=0, tris=0)
    for n, d in tex.items(): b += struct.pack('<i', 1)+s_(n)+struct.pack('<i', len(d))+d
    b += struct.pack('<i', len(mats)); ix = {m['name']: i for i, m in enumerate(mats)}
    for m in mats:
        b += s_(m['name'])+s_(m['shader'])+struct.pack('<bbi', m.get('blend', 0), m.get('at', 0), m.get('depth', 0))+struct.pack('<i', len(m['props']))
        for p, v in m['props']: b += s_(p)+struct.pack('<10f', *(list(v) if np.ndim(v) else [v]+[0.]*9))
        b += struct.pack('<i', len(m['samplers']))
        for a, sl, t in m['samplers']: b += s_(a)+struct.pack('<i', sl)+s_(t)
    def go(n):
        if 'v' in n:
            v = np.ascontiguousarray(n['v'], '<f4'); i = np.ascontiguousarray(n['idx'], '<u2').ravel(); assert len(v) <= 65535 and v.shape[1] == 11 and np.isfinite(v).all(), n['name']; p = v[:, :3].astype(float); c = (p.min(0)+p.max(0))/2
            b.extend(struct.pack('<i', 2)+s_(n['name'])+struct.pack('<ib', 0, 1)+struct.pack('<3b', *n['f'])+struct.pack('<i', len(v))+v.tobytes()+struct.pack('<i', len(i))+i.tobytes()+struct.pack('<2i2f', ix[n['mat']], n['layer'], *n['lod'])+struct.pack('<4fb', *c, 8. if n.get('big') else float(np.sqrt(((p-c)**2).sum(1)).max()), n['rend']))
            st['meshes'] += 1; st['verts'] += len(v); st['tris'] += len(i)//3
        else:
            b.extend(struct.pack('<i', 1)+s_(n['name'])+struct.pack('<ib', len(n['kids']), 1)+struct.pack('<16f', *n['m'].ravel()))
            for k in n['kids']: go(k)
    go(root); open(path, 'wb').write(b); st['MB'] = round(len(b)/1e6, 1); return st
def quat(R):
    """rotation (column form) to x y z w"""
    t = [1+R[0, 0]-R[1, 1]-R[2, 2], 1-R[0, 0]+R[1, 1]-R[2, 2], 1-R[0, 0]-R[1, 1]+R[2, 2], 1+np.trace(R)]; i = int(np.argmax(t)); s = 2*np.sqrt(t[i])
    q = [(s/4, (R[0, 1]+R[1, 0])/s, (R[0, 2]+R[2, 0])/s, (R[2, 1]-R[1, 2])/s), ((R[0, 1]+R[1, 0])/s, s/4, (R[1, 2]+R[2, 1])/s, (R[0, 2]-R[2, 0])/s), ((R[0, 2]+R[2, 0])/s, (R[1, 2]+R[2, 1])/s, s/4, (R[1, 0]-R[0, 1])/s), ((R[2, 1]-R[1, 2])/s, (R[0, 2]-R[2, 0])/s, (R[1, 0]-R[0, 1])/s, s/4)][i]; return np.array(q)
def ksanim(path, tracks):
    """tracks: {node name: [4x4 row-form local matrix per frame]}"""
    b = struct.pack('<2i', 2, len(tracks))
    for n, fr in tracks.items():
        b += s_(n)+struct.pack('<i', len(fr)); last = None
        for M in fr:
            M = np.asarray(M, float); sc = np.linalg.norm(M[:3, :3], axis=1); q = quat((M[:3, :3]/sc[:, None]).T); q = -q if (last is not None and q@last < 0) or (last is None and q[3] < 0) else q; last = q; b += struct.pack('<10f', *q, *M[3, :3], *sc)
    open(path, 'wb').write(b)
