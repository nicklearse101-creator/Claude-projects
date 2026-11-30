"""The front wing's SHOULDER roll, built curves first (27 Nov).

Kunos's wing turns from its side skin over to its top (beside the bonnet gap) through a smooth roll of vertex rows that
run the whole wing's length: the skin's top row (normal tilted ~30 deg from +x), then rows at ~51, 66, 74, 79, 84 and
89 deg (the flat top), then a fold into the bonnet gap (135 deg, not built here). Some rows are partial (74 deg
behind z 0.82, 84 deg ahead of 1.08).

Rows = mutual vertex chains along the car (neighbour with the most similar normal); each row is x(z), y(z) through its
vertices (PCHIP: rows are graphs over z). Stations at constant z (every STEP and at every row vertex); per station the
rows present there, ordered by tilt, joined as a rounded facet polygon (flare_build.rounded_profile: straight facets,
corners rounded with arms shared by turn); columns at fixed fractions of the profile's TURN (tilt), so the same part of
the roll lies on the same column at every station. One structured grid face.
    python shoulder_build.py CAR_DIR OUT_DIR"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wingskin_build as WS, flare_build as FB

TILT_LEVELS = (30, 51, 66, 74, 79, 84, 89)          # Kunos's rows by mean normal tilt (deg from +x)
STEP = float(os.environ.get('SH_STEP', 0.008))
NCOL = int(os.environ.get('SH_NCOL', 48))
SKIRT = float(os.environ.get('SH_SKIRT', 0.006))     # (30 Nov) the skirt past the bottom edge, its least length
NSKIRT = int(os.environ.get('SH_NSKIRT', 6))
LIP_Y = 0.6355                                       # the headlamp-top lip row (piece 0's edge over the lamp)


def rows(car, verbose=True):
    X, NX, tilt = WS.skin_vertices(car)
    ch = [r for r in WS.shoulder_rows(X, NX, WS.skin_vertices.nb) if np.ptp(X[r, 2]) > 0.3 and tilt[r].mean() < 100]
    # chains -> levels (nearest mean tilt); chains of one level are merged (the skin's top row is two chains: 27-37 deg
    # behind z 1.37, 28-32 ahead)
    R = {}
    for r in ch:
        k = int(np.argmin([abs(tilt[r].mean() - t) for t in TILT_LEVELS]))
        if abs(tilt[r].mean() - TILT_LEVELS[k]) > 6: continue
        R.setdefault(k, []).append(r)
    # a level's chains must lie along the roll: within 60 mm under the 51 deg row (a skin chain beside the flare also
    # has a ~30 deg normal)
    if 1 in R:
        Q1 = X[np.concatenate(R[1])]; Q1 = Q1[np.argsort(Q1[:, 2])]
        y51 = lambda z: np.interp(z, Q1[:, 2], Q1[:, 1])
        for k in list(R):
            R[k] = [r for r in R[k] if np.median(y51(X[r, 2]) - X[r, 1]) < 0.06]
    # (30 Nov) the FRONT CORNER: Kunos's rows run on past where the normal test lets go (the corner wraps forward, normals
    # turn to +z), each at nearly constant x, down to the headlamp-top lip (y 0.6355): carried on vertex by vertex, the
    # straightest mesh step ahead (direction within ~35 deg of the row's last step), until the lip
    if os.environ.get('SH_FRONT', '1') == '1':
        nb = WS.skin_vertices.nb
        for k, rs in R.items():
            ir = max(range(len(rs)), key=lambda i: X[rs[i], 2].max()); r = rs[ir]
            if X[r[0], 2] > X[r[-1], 2]: r = r[::-1]                  # (chains run either way) front end last
            if X[r[-1], 2] < 1.75: continue
            ch = list(r)
            while X[ch[-1], 1] > LIP_Y + 4e-4 and len(ch) < len(r) + 12:
                d0 = X[ch[-1]] - X[ch[-2]]; d0 /= np.linalg.norm(d0); best = None
                for j in nb[ch[-1]]:
                    d = X[j] - X[ch[-1]]
                    if d[2] < -1e-4 or j in ch: continue
                    c = d @ d0 / np.linalg.norm(d)
                    if c > 0.8 and (best is None or c > best[0]): best = (c, j)
                if best is None: break
                ch.append(best[1])
            if len(ch) > len(r): rs[ir] = np.array(ch)
    out = {}
    for k, rs in sorted(R.items()):
        if not rs: continue
        Q = X[np.concatenate(rs)]; T = tilt[np.concatenate(rs)]; o = np.argsort(Q[:, 2]); Q, T = Q[o], T[o]
        keep = np.r_[True, np.diff(Q[:, 2]) > 1e-4]; Q, T = Q[keep], T[keep]
        out[k] = (Q, T)
        if verbose: print(f'row {TILT_LEVELS[k]:3d} deg: {len(Q):3d} vertices, z {Q[:, 2].min():.3f}..{Q[:, 2].max():.3f}', flush=True)
    return out


def at(row, z):
    """row's (x, y) at z (PCHIP over z); nan outside its z range"""
    from scipy.interpolate import PchipInterpolator
    Q = row[0]; ok = (z >= Q[0, 2] - 1e-9) & (z <= Q[-1, 2] + 1e-9)
    x = np.full(len(z), np.nan); y = np.full(len(z), np.nan)
    if len(Q) >= 2:
        x[ok] = PchipInterpolator(Q[:, 2], Q[:, 0])(z[ok]); y[ok] = PchipInterpolator(Q[:, 2], Q[:, 1])(z[ok])
    return x, y


def top_boundary(car):
    """piece 0's top edge along the wing (its boundary on the bonnet-gap side): the fold's return row (normal ~135 deg,
    z 0.72 - 1.88) and, behind it, the edge turning out to the door (the wing's top narrows to the A-pillar). Ordered by z."""
    import panel_fit as PF
    V, F, N = PF.load_mesh(car, 'GEO_body', raw=True)
    p = PF.crease_pieces(V, F, N)[0]; cc = V[p].mean(1); P0 = p[(cc[:, 0] > 0.5) & (cc[:, 2] > 0.6) & (cc[:, 1] > 0.15)]
    kk = np.round(V / 1e-6).astype(np.int64); _, wid = np.unique(kk, axis=0, return_inverse=True); wid = wid.ravel()
    rep = np.zeros(wid.max() + 1, int); rep[wid] = np.arange(len(wid))
    G = wid[P0]; E = np.sort(np.r_[G[:, [0, 1]], G[:, [1, 2]], G[:, [2, 0]]], 1); u, c = np.unique(E, axis=0, return_counts=True)
    be = u[c == 1]; M = V[rep[be]].mean(1); be = be[(M[:, 1] > 0.6) & (M[:, 0] < 0.70) & (M[:, 2] > 0.6)]
    Q = np.unique(V[rep[np.unique(be)]], axis=0)
    # the part from the door to the front corner's turn (the front corner, along y 0.6355, is not the shoulder's)
    keep = (Q[:, 0] < 0.6935) & (Q[:, 1] > 0.64)
    if os.environ.get('SH_FRONT', '1') == '1':
        keep |= (Q[:, 0] < 0.6240) & (Q[:, 2] > 1.87)                 # (30 Nov) the fold's end at the front tip, down to the lip
    Q = Q[keep]
    return Q[np.argsort(Q[:, 2])]


def lip_rows(car):
    """(30 Nov) the headlamp-top lip: piece 0's two rows over the lamp opening, y 0.6355 (its edge) and 0.637 (1.5 mm
    above, same x), z 1.72 .. the front tip; each as (Q, tilt) by z like a shoulder row"""
    X, NX, tilt = WS.skin_vertices(car)
    out = []
    for y in (LIP_Y, 0.6370):
        m = (np.abs(X[:, 1] - y) < 3e-4) & (X[:, 2] > 1.72) & (tilt < 100) & (X[:, 0] > 0.62)
        Q = X[m]; o = np.argsort(Q[:, 2]); out.append((Q[o], tilt[m][o]))
    return out


def columns(C, n, z):
    """n grid columns on the station profile C (x, y): at fixed fractions of 0.3 x the cumulative absolute turn + 0.7 x
    the arc length (columns by turn alone crowded at the fold: FreeCAD's surface rang; |ang - ang0| ran backwards where
    the tangent wiggles: folds)"""
    tg = np.gradient(C, axis=0); ang = np.unwrap(np.arctan2(tg[:, 1], tg[:, 0]))
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    ct = np.r_[0, np.cumsum(np.abs(np.diff(ang)))]
    wt = float(os.environ.get('SH_WTURN', 0.3)); w = wt * ct / max(ct[-1], 1e-9) + (1 - wt) * s / s[-1]
    t = np.linspace(0, 1, n)
    return np.c_[np.interp(t, w, C[:, 0]), np.interp(t, w, C[:, 1]), np.full(n, z)]


def grid(Rw, B, lips=None):
    """B: the top boundary (x, y, z by z): every station's last point. lips (30 Nov): the lamp-top lip rows - ahead of
    where the skin's top row (30 deg) ends on the lip, a station's profile starts on the lip instead; a row that has
    reached the lip has ended (each row of the front corner runs down onto it)"""
    z0 = max(Rw[0][0][0, 2], B[0, 2]) + 1e-4; z1 = min(Rw[0][0][-1, 2], B[-1, 2]) - 1e-4
    if lips is not None: z1 = min(lips[0][0][-1, 2], B[-1, 2]) - 1e-4
    zs = np.unique(np.r_[np.arange(z0, z1, STEP), z1, np.concatenate([q[0][:, 2] for q in Rw.values()]), B[:, 2]])
    zs = zs[(zs >= z0) & (zs <= z1)]
    # stations at least 3 mm apart (FreeCAD's interpolating surface rang between stations 0.3 mm apart: slivers along the roll)
    keep = [0]
    for i in range(1, len(zs)):
        if zs[i] - zs[keep[-1]] >= 0.003: keep.append(i)
        elif i == len(zs) - 1: keep[-1] = i                       # the end station replaces one closer than 3 mm
    zs = zs[keep]
    XY = {k: at(Rw[k], zs) for k in Rw}
    LP = [at(l, zs) for l in lips] if lips is not None else None
    z30 = Rw[0][0][-1, 2]
    bx = np.interp(zs, B[:, 2], B[:, 0]); by = np.interp(zs, B[:, 2], B[:, 1])
    G, GF, EDGE, PS = [], [], [], []
    for j, z in enumerate(zs):
        # the rows present here that lie before the boundary along the profile (x falls along it: over the top to the gap)
        pts = [(XY[k][0][j], XY[k][1][j]) for k in sorted(Rw) if np.isfinite(XY[k][0][j]) and (k == 0 or XY[k][0][j] > bx[j] + 0.0015)]
        if LP is not None and z > z30:
            pts = [(LP[0][0][j], LP[0][1][j]), (LP[1][0][j], LP[1][1][j])] + pts
        pts.append((bx[j], by[j]))
        if LP is not None:
            # a row ending on the lip comes within a mm of the lip's points (and dips below the 0.637 row): points
            # closer than 1.5 mm to the last kept one are left out (the boundary always kept: then the one before goes)
            kp = [pts[0]]; ylo = LP[1][1][j] + 0.0005 if z > z30 else -9.0
            for i_, q in enumerate(pts[1:]):
                if np.hypot(q[0] - kp[-1][0], q[1] - kp[-1][1]) >= 0.0015 and (i_ == 0 or i_ == len(pts) - 2 or q[1] > ylo): kp.append(q)
            if kp[-1] != pts[-1]:
                if np.hypot(pts[-1][0] - kp[-1][0], pts[-1][1] - kp[-1][1]) < 0.0015 and len(kp) > 1: kp[-1] = pts[-1]
                else: kp.append(pts[-1])
            pts = kp
        P = np.array(pts)                                         # (x, y): profile in the station plane, skin top first
        PS.append(P)
        C, ci = FB.rounded_profile(np.c_[P[:, 1], P[:, 0]])       # (y, x) as (d, x): it only needs a 2D polyline
        C = C[:, ::-1]                                            # back to (x, y)
        G.append(columns(C, NCOL, z))
    if LP is not None:
        # (30 Nov) the grid FreeCAD gets: each profile carried on past its bottom edge (row 30, then the lamp lip) by a
        # straight SKIRT, and the face trimmed on the bottom edge (trim_outer). Columns are counted from the gap-side
        # boundary B: behind row 30's end at fixed fractions of each profile (as before), ahead of it with the spacing
        # frozen at that station - the real roll narrows to 2.3 mm at the front tip (48 columns 0.05 mm apart made
        # FreeCAD's surface ripple) and its columns run off its bottom edge into the skirt instead of crowding; the fold
        # by B keeps its columns (columns sliding across it rang: streaks along the gap edge). The skirt's direction is
        # the first facet's, smoothed along the car (it turns 50 deg where row 30 ends) and rounded into the profile.
        d0 = np.array([(P_[0] - P_[1]) / np.linalg.norm(P_[0] - P_[1]) for P_ in PS])
        sg_ = 0.010; W_ = np.exp(-0.5 * ((zs[:, None] - zs[None, :]) / sg_) ** 2); ds = W_ @ d0; ds /= np.linalg.norm(ds, axis=1)[:, None]
        wt = float(os.environ.get('SH_WTURN', 0.3)); ref = None; dw = 1.0 / (NCOL - 1)
        for j, z in enumerate(zs):
            P = PS[j]
            Cr, _ = FB.rounded_profile(np.c_[P[:, 1], P[:, 0]]); Cr = Cr[:, ::-1]
            Lr = float(np.linalg.norm(np.diff(Cr, axis=0), axis=1).sum())
            tg = np.gradient(Cr[::-1], axis=0); ang = np.unwrap(np.arctan2(tg[:, 1], tg[:, 0])); Tr = float(np.abs(np.diff(ang)).sum())
            if z >= z30 and ref is None: ref = (Lr, Tr)
            Lref, Tref = ref if ref is not None else (Lr, Tr)
            wend = wt * Tr / max(Tref, 1e-9) + (1 - wt) * Lr / Lref
            S = max(SKIRT, (1 + NSKIRT * dw - wend) * Lref / (1 - wt) + 0.002)
            Q = np.r_[[P[0] + ds[j] * S], P]
            C, _ = FB.rounded_profile(np.c_[Q[:, 1], Q[:, 0]]); C = C[:, ::-1][::-1]        # from B down to the skirt's end
            tg = np.gradient(C, axis=0); ang = np.unwrap(np.arctan2(tg[:, 1], tg[:, 0]))
            sa = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; ct = np.r_[0, np.cumsum(np.abs(np.diff(ang)))]
            w = wt * ct / max(Tref, 1e-9) + (1 - wt) * sa / Lref
            t = np.arange(NCOL + NSKIRT) * dw
            if w[-1] < t[-1]: print(f'station z {z:.3f}: skirt short (w {w[-1]:.3f} < {t[-1]:.3f})', flush=True)
            GF.append(np.c_[np.interp(t, w, C[:, 0]), np.interp(t, w, C[:, 1]), np.full(len(t), z)]); EDGE.append([P[0, 0], P[0, 1], z])
    if LP is not None:
        GF = np.array(GF)
        sg2 = float(os.environ.get('SH_FRONT_SMOOTH', 0))
        if sg2 > 0:
            # (30 Nov) the front corner's stations change shape from one to the next (rows ending on the lip, PCHIP rows
            # kinked at every vertex): lumps in grey. Each grid column smoothed along the car there (Gaussian over z,
            # sigma 4 mm, fading in from z 1.78); the gap-side boundary B (last column) is left exact
            wz = np.clip((zs - 1.78) / 0.03, 0, 1)
            W2 = np.exp(-0.5 * ((zs[:, None] - zs[None, :]) / sg2) ** 2); W2 /= W2.sum(1, keepdims=True)
            Sm = np.einsum('ij,jcd->icd', W2, GF); Sm[:, :, 2] = GF[:, :, 2]
            GF[:, :-1] = GF[:, :-1] * (1 - wz[:, None, None]) + Sm[:, :-1] * wz[:, None, None]
        if os.environ.get('SH_NFIT', '0') == '1' and CAR_[0]:
            # (30 Nov) the front corner refitted to Kunos's vertices AND its normal field (corner_fit.py): through its
            # vertex rows alone the isophotes were chaotic (its vertices wobble about the fair surface its normals show)
            import corner_fit as CF, panel_fit as PF
            V_, F_, N_ = PF.load_mesh(CAR_[0], 'GEO_body', raw=True); F0_ = PF.crease_pieces(V_, F_, N_)[0]
            c_ = V_[F0_].mean(1); F0_ = F0_[(c_[:, 0] > 0.6) & (c_[:, 2] > 1.68) & (c_[:, 1] > 0.6)]
            X_, NX_, t_ = WS.skin_vertices(CAR_[0])
            mk = (X_[:, 2] > 1.74) & (X_[:, 1] > LIP_Y - 1e-4) & (t_ < 100) & (X_[:, 0] > 0.6)
            i0 = int(np.searchsorted(zs, float(os.environ.get('SH_NFIT_Z0', 1.76))))
            # nodes on the face: past the gap-side fold (columns 0-1) and before the bottom edge (the skirt beyond it lies
            # near Kunos's skin below row 30 - its normals there pulled the corner 8-11 deg off)
            ke = [int(np.argmin(np.linalg.norm(GF[j, :, :2] - np.array(EDGE[j][:2]), axis=1))) for j in range(len(zs))]
            valid = np.zeros(GF.shape[:2], bool)
            pin = np.zeros(GF.shape[:2], bool)
            for j, k_ in enumerate(ke): valid[j, 2:k_ + 1] = True; pin[j, max(k_ - 1, 0):k_ + 2] = True
            GF, _ = CF.fit(GF, i0, len(zs), V_, F0_, N_, X_[mk], WN=float(os.environ.get('SH_NFIT_WN', 5.0)), LAM=float(os.environ.get('SH_NFIT_LAM', 0.01)), valid=valid, mu_=int(os.environ.get('SH_NFIT_MU', 27)), mv_=int(os.environ.get('SH_NFIT_MV', 40)), pin_nodes=pin)
        if os.environ.get('SH_SFIT', '1') == '1' and LP is not None:
            # (30 Nov) the front corner as ONE smooth surface fitted to the grid (weak), Kunos's vertices and its normal
            # field (corner_fit.fit_surface): through the vertex rows alone its isophotes were chaotic (Kunos's vertices
            # wobble about the fair surface its normals show; FreeCAD interpolating every jittery node rang)
            import corner_fit as CF, panel_fit as PF
            V_, F_, N_ = PF.load_mesh(CAR_[0], 'GEO_body', raw=True); F0_ = PF.crease_pieces(V_, F_, N_)[0]
            c_ = V_[F0_].mean(1); F0_ = F0_[(c_[:, 0] > 0.6) & (c_[:, 2] > 1.68) & (c_[:, 1] > 0.6)]
            X_, NX_, t_ = WS.skin_vertices(CAR_[0])
            mk = (X_[:, 2] > 1.74) & (X_[:, 1] > LIP_Y - 1e-4) & (t_ < 100) & (X_[:, 0] > 0.6)
            ke = [int(np.argmin(np.linalg.norm(GF[j, :, :2] - np.array(EDGE[j][:2]), axis=1))) for j in range(len(zs))]
            valid = np.zeros(GF.shape[:2], bool); pin = np.zeros(GF.shape[:2], bool)
            for j, k_ in enumerate(ke): valid[j, 2:k_ + 1] = True; pin[j, 0] = True   # the gap-side column held (holding the trim edge's nodes too brought lumps and a crack back along it)
            iu = int(np.searchsorted(zs, float(os.environ.get('SH_NFIT_Z0', 1.76)))); ns_ = len(zs) - iu + 6
            GF = CF.fit_surface(GF, iu, len(zs), V_, F0_, N_, X_[mk], mu=int(ns_ / float(os.environ.get('SH_SM_U', 2.0))),
                                mv=int(GF.shape[1] / float(os.environ.get('SH_SM_V', 2.0))), valid=valid, pin=pin,
                                w_node=float(os.environ.get('SH_W_NODE', 0.1)), w_norm=float(os.environ.get('SH_W_NORM', 0.02)),
                                lam=float(os.environ.get('SH_SM_LAM', 0.02)), w_vert=float(os.environ.get('SH_W_VERT', 3.0)),
                                keep_fold=int(os.environ.get('SH_KEEP_FOLD', 16)))
        if os.environ.get('SH_SMOOTH', '0') == '1' and LP is not None:
            import corner_fit as CF
            iu = int(np.searchsorted(zs, float(os.environ.get('SH_NFIT_Z0', 1.76))))
            ns_ = len(zs) - iu + 6
            GF = CF.smooth_ls(GF, iu, len(zs), mu=int(ns_ / float(os.environ.get('SH_SM_U', 2.0))), mv=int(GF.shape[1] / float(os.environ.get('SH_SM_V', 2.0))),
                              lam=float(os.environ.get('SH_SM_LAM', 0.02)), keep_cols=(0,))
        if os.environ.get('SH_UNTANGLE', '0') == '1' and LP is not None:
            import corner_fit as CF
            iu = int(np.searchsorted(zs, float(os.environ.get('SH_NFIT_Z0', 1.76))))
            GF = CF.untangle(GF, iu, len(zs), sigma=float(os.environ.get('SH_UNT_SIGMA', 2.0)), keep_cols=(0,))   # B (gap-side boundary) is column 0 of GF
        # (30 Nov) the trim edge for FreeCAD, dense: row 30 up to its end on the lip, the exact corner vertex there, then the
        # lip, every 1 mm (one point per station cut the corner where row 30 meets the lip: that vertex 1.5 mm off)
        # (dense only ahead of z 1.70: behind it the station points; row 30's two chains meet at z 1.37, PCHIP swings there)
        zz = np.arange(1.70, zs[-1], 0.001); zz = np.unique(np.r_[zz, zs, Rw[0][0][-1, 2]]); zz = zz[(zz >= zs[0]) & (zz <= zs[-1])]
        zz = zz[(zz >= 1.70) | np.isin(zz, zs)]
        r30 = at(Rw[0], zz); lp = at(lips[0], zz); onl = zz > z30
        ED = np.c_[np.where(onl, lp[0], r30[0]), np.where(onl, lp[1], r30[1]), zz]
        ED = ED[np.isfinite(ED).all(1)]
        GRID_EDGE[0] = ED
        return zs, np.array(G), GF, np.array(EDGE)
    return zs, np.array(G)


CAR_ = [None]
GRID_EDGE = [None]


def build(car, out):
    CAR_[0] = car
    Rw = rows(car)
    B = top_boundary(car)
    print(f'top boundary: {len(B)} vertices, z {B[0, 2]:.3f}..{B[-1, 2]:.3f}', flush=True)
    lips = lip_rows(car) if os.environ.get('SH_FRONT', '1') == '1' else None
    if lips is None:
        zs, G = grid(Rw, B); GF = G; extra = {}
    else:
        zs, G, GF, EDGE = grid(Rw, B, lips)
        # FreeCAD gets the skirted grid bottom first, gap-side boundary B last (as before: with B first, at v0, FreeCAD's
        # surface had 1.1 mm spikes all along B) and keeps vt(u)..v1 (trim_keep high)
        # and the bottom edge (row 30, then the lamp lip) as the trim; 'grid' (saved) stays the real roll, bottom edge first
        if GRID_EDGE[0] is not None:
            # (30 Nov) the dense trim edge projected onto the FINAL (fitted) grid surface: the shoulder is trimmed on it and
            # the skin below takes it as its top outline - both on one line (the skin followed the pre-fit edge: a hairline
            # gap along the join and a 1 mm triangle at the lip)
            import corner_fit as CF, flare_build as FB
            Pg_, Fg_ = FB.grid_mesh(GF); ED = GRID_EDGE[0].copy(); fr_ = ED[:, 2] > 1.70
            ED[fr_] = CF.closest_on_tris(ED[fr_], Pg_[Fg_][Pg_[Fg_].mean(1)[:, 2] > 1.65])
            GRID_EDGE[0] = ED
        extra = dict(trim_outer=((GRID_EDGE[0] if GRID_EDGE[0] is not None else EDGE) * 1000).tolist(), trim_keep='high', approx_tol=float(os.environ.get('SH_TOL', 0.02)))
        print(f'skirted grid {GF.shape[0]} x {GF.shape[1]}: skirt {SKIRT * 1e3:.0f} mm, skirt end at the tip {np.linalg.norm(GF[-1, -1] - EDGE[-1]) * 1e3:.0f} mm from the edge; bottom edge {len(EDGE)} points', flush=True)
    print(f'grid: {len(zs)} stations (z {zs[0]:.3f}..{zs[-1]:.3f}) x {G.shape[1]} columns', flush=True)
    res = [dict(name='shoulder:L', structured=True, maxlen=float(os.environ.get('SH_MAXLEN', 5)), grid=(GF[:, ::-1] * 1000 if lips is not None else G * 1000).tolist(),
                frame=[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1.0, 0, 0]], **extra)]
    os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, 'panels_fit.json'), 'w'))
    extra2 = {}
    if lips is not None:
        # (30 Nov) the shoulder's bottom edge and the 2 columns above it ON the final (fitted) surface, per station: the
        # skin below takes its edge data (position + slope) from these
        ke = [int(np.argmin(np.linalg.norm(GF[j, :, :2] - EDGE[j][:2], axis=1))) for j in range(len(zs))]
        extra2 = {'grid_full': GF, 'edge': EDGE, 'edge_dense': GRID_EDGE[0], 'bottom3': np.array([GF[j, [k_, max(k_ - 1, 0), max(k_ - 2, 0)]] for j, k_ in enumerate(ke)])}
    np.savez(os.path.join(out, 'shoulder_grid.npz'), grid=G, z=zs, **extra2)
    print('saved', os.path.join(out, 'panels_fit.json'), flush=True)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
