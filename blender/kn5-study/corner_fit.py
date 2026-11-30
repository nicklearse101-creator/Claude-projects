"""Normal-guided refit of a structured grid's region (30 Nov; first used on the front wing's shoulder corner).

A grid built through Kunos's vertex rows inherits the lumps of its low-poly vertex positions (they wobble ~0.3-0.6 mm
about the fair surface its NORMALS describe: its shading is fair, our isophotes were chaotic). Each grid node is moved
along the grid's normal by delta, one least-squares solve over the region's nodes:
  - Kunos's vertices: the displaced surface through them (bilinear in the grid cell they project into), weight 1
  - Kunos's interpolated normal field at every node: the displaced surface's tangents square to it (linear in delta's
    differences along stations and columns), weight WN
  - delta = one cubic tensor B-spline over (station, column), its controls' second differences weighted LAM
  - delta held at 0 on the region's first stations (fading out over FADE stations), on the last column (the
    gap-side boundary) and on pin_nodes (the trim edge: the face is trimmed on Kunos's lip there)
    fit(G, i0, i1, kV, kF, kN, Xk) -> G'"""
import numpy as np
from scipy.sparse import lil_matrix, vstack, csr_matrix
from scipy.sparse.linalg import lsqr
from scipy.spatial import cKDTree


def node_normals(G):
    Su = np.gradient(G, axis=0); Sv = np.gradient(G, axis=1)
    n = np.cross(Su, Sv); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-15)
    return n, Su, Sv


def interp_normals(X, V, F, N):
    """Kunos's interpolated (Phong) normal at the projection of each point X onto the triangles (V, F, N), and the
    distance to that triangle"""
    Nn = N / np.linalg.norm(N, axis=1)[:, None]; T = V[F]; tc = cKDTree(T.mean(1))
    out = np.zeros_like(X); dist = np.zeros(len(X))
    for i, (x, kk) in enumerate(zip(X, tc.query(X, 12)[1])):
        best = None
        for t in kk:
            a, b, c = T[t]; n = np.cross(b - a, c - a); n /= np.linalg.norm(n); h = (x - a) @ n; p = x - h * n
            v0, v1, v2 = b - a, c - a, p - a
            d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1; den = d00 * d11 - d01 * d01
            w1 = (d11 * d20 - d01 * d21) / den; w2 = (d00 * d21 - d01 * d20) / den; w0 = 1 - w1 - w2
            key = (min(w0, w1, w2) >= -1e-6, -abs(h))
            if best is None or key > best[0]:
                best = (key, w0 * Nn[F[t, 0]] + w1 * Nn[F[t, 1]] + w2 * Nn[F[t, 2]], abs(h), min(w0, w1, w2) >= -1e-6)
        out[i] = best[1] / np.linalg.norm(best[1]); dist[i] = best[2] if best[3] else 1.0
    return out, dist


def fit(G, i0, i1, kV, kF, kN, Xk, WN=1.0, LAM=0.05, pin_last_col=True, fade=4, maxdist=0.003, verbose=True, mu_=0, mv_=0, valid=None, DAMP=0.3, pin_nodes=None):
    """G (ns, nc, 3) grid; region = stations i0..i1-1 (all columns); returns the displaced grid"""
    R = G[i0:i1]; ns, nc = R.shape[:2]; nn_ = ns * nc
    idx = lambda i, j: i * nc + j
    n, Su, Sv = node_normals(G); n, Su, Sv = n[i0:i1], Su[i0:i1], Sv[i0:i1]
    # Kunos vertices: nearest node -> the cell around it holding the vertex, local (a, b) on the cell's edges
    tree = cKDTree(R.reshape(-1, 3)); A1 = lil_matrix((len(Xk), nn_)); b1 = np.zeros(len(Xk)); ok1 = np.zeros(len(Xk), bool)
    for k, x in enumerate(Xk):
        d, q = tree.query(x); i, j = divmod(int(q), nc)
        if d > 0.02: continue
        best = None
        for ii in (i - 1, i):
            for jj in (j - 1, j):
                if ii < 0 or jj < 0 or ii + 1 >= ns or jj + 1 >= nc: continue
                P00, P10, P01 = R[ii, jj], R[ii + 1, jj], R[ii, jj + 1]
                M = np.c_[P10 - P00, P01 - P00]; ab = np.linalg.lstsq(M, x - P00, rcond=None)[0]
                out = max(0, -ab[0], ab[0] - 1, -ab[1], ab[1] - 1)
                if best is None or out < best[0]: best = (out, ii, jj, np.clip(ab, 0, 1))
        if best is None or best[0] > 0.3: continue
        _, ii, jj, (a, b) = best
        w = {(ii, jj): (1 - a) * (1 - b), (ii + 1, jj): a * (1 - b), (ii, jj + 1): (1 - a) * b, (ii + 1, jj + 1): a * b}
        Pb = sum(wv * R[c] for c, wv in w.items()); nb = sum(wv * n[c] for c, wv in w.items()); nb /= np.linalg.norm(nb)
        for c, wv in w.items(): A1[k, idx(*c)] = wv
        b1[k] = (x - Pb) @ nb; ok1[k] = True
    A1 = csr_matrix(A1)[ok1]; b1 = b1[ok1]
    # normals: (S + delta' n) . Nk = 0  ->  delta' (n . Nk) = -S . Nk  (central differences on the grid)
    Nk, dk = interp_normals(R.reshape(-1, 3), kV, kF, kN); Nk = Nk.reshape(ns, nc, 3); dk = dk.reshape(ns, nc)
    A2 = lil_matrix((2 * nn_, nn_)); b2 = np.zeros(2 * nn_); ok2 = np.zeros(2 * nn_, bool); r = 0
    for i in range(ns):
        for j in range(nc):
            g = n[i, j] @ Nk[i, j]
            if dk[i, j] > maxdist or g < 0.5 or (valid is not None and not valid[i0 + i, j]): r += 2; continue   # off Kunos's surface / outside the face (skirt, fold): no normal data
            for lo, hi, S in (((i - 1, j), (i + 1, j), Su[i, j]), ((i, j - 1), (i, j + 1), Sv[i, j])):
                lo = (max(lo[0], 0), max(lo[1], 0)); hi = (min(hi[0], ns - 1), min(hi[1], nc - 1))
                h = (hi[0] - lo[0]) + (hi[1] - lo[1])
                if h == 0: r += 1; continue
                A2[r, idx(*hi)] = g / h * WN; A2[r, idx(*lo)] = -g / h * WN; b2[r] = -(S @ Nk[i, j]) * WN; ok2[r] = True; r += 1
    A2 = csr_matrix(A2)[ok2]; b2 = b2[ok2]
    # pins: the rear stations (weight fading over FADE stations) and the gap-side boundary column
    A4 = lil_matrix((nn_, nn_))
    for i in range(ns):
        wp = 100.0 * max(0.0, 1 - i / fade)
        for j in range(nc):
            w_ = max(wp, 100.0 if (pin_last_col and j == nc - 1) else 0.0, 100.0 if (pin_nodes is not None and pin_nodes[i0 + i, j]) else 0.0)
            if w_ > 0: A4[idx(i, j), idx(i, j)] = w_
    A4 = csr_matrix(A4)
    # delta as ONE smooth tensor B-spline over (station, column) - per-node unknowns came out as checkerboard noise
    # (the normal rows' central differences leave odd and even nodes free of each other)
    import panel_fit as PF
    mu = mu_ or max(5, ns // 3); mv = mv_ or max(5, nc // 5)
    Bu = PF.basis(np.arange(ns, dtype=float), PF.knots(mu, 0, ns - 1), mu); Bv = PF.basis(np.arange(nc, dtype=float), PF.knots(mv, 0, nc - 1), mv)
    Bm = csr_matrix(np.kron(Bu, Bv))
    Rg = csr_matrix(np.r_[np.kron(PF.diff2(mu), np.eye(mv)), np.kron(np.eye(mu), PF.diff2(mv))] * LAM)
    # off the face (skirt): delta held near 0 (no data there: it grew to 25 mm and rang into the face's edge)
    off_ = np.ones(nn_, bool) if valid is None else ~valid[i0:i1].reshape(-1)
    A5 = csr_matrix((np.full(off_.sum(), DAMP), (np.arange(off_.sum()), np.nonzero(off_)[0])), shape=(off_.sum(), nn_)) if valid is not None else csr_matrix((0, nn_))
    A = vstack([A1 @ Bm, A2 @ Bm, Rg, A4 @ Bm, A5 @ Bm]).tocsr(); b = np.r_[b1, b2, np.zeros(Rg.shape[0]), np.zeros(nn_), np.zeros(A5.shape[0])]
    cf = np.linalg.lstsq(A.toarray(), b, rcond=None)[0]; delta = Bm @ cf
    res1 = np.abs(A1 @ delta - b1) * 1e3
    if verbose:
        print(f'corner fit: {ns} x {nc} nodes, {len(b1)} Kunos vertices (off before median {np.median(np.abs(b1)) * 1e3:.2f} max {np.abs(b1).max() * 1e3:.2f} mm, '
              f'after median {np.median(res1):.2f} max {res1.max():.2f}), {len(b2)} normal rows; delta max {np.abs(delta).max() * 1e3:.2f} mm', flush=True)
    G2 = G.copy(); G2[i0:i1] = R + delta.reshape(ns, nc)[..., None] * n
    if verbose:
        use = (dk < maxdist) & (valid[i0:i1] if valid is not None else True)
        for nm_, GG in (('before', G), ('after', G2)):
            n2 = node_normals(GG)[0][i0:i1]; a_ = np.degrees(np.arccos(np.clip(np.abs((n2 * Nk).sum(-1)), -1, 1)))[use]
            print(f'  normals vs Kunos {nm_}: median {np.median(a_):.2f} p95 {np.percentile(a_, 95):.2f} max {a_.max():.1f} deg ({use.sum()} nodes)', flush=True)
    return G2, delta.reshape(ns, nc)


def closest_on_tris(X, T):
    """closest point on the triangles T (m, 3, 3) for each X (nearest 16 by centroid)"""
    tc = cKDTree(T.mean(1)); out = np.empty_like(X)
    for k, (x, kk) in enumerate(zip(X, tc.query(X, 16)[1])):
        best = None
        for t in kk:
            a, b, c = T[t]; ab, ac, ap = b - a, c - a, x - a
            M = np.array([[ab @ ab, ab @ ac], [ab @ ac, ac @ ac]])
            uv = np.linalg.solve(M, [ab @ ap, ac @ ap]) if abs(np.linalg.det(M)) > 1e-30 else np.zeros(2)
            u_, v_ = uv
            if u_ < 0 or v_ < 0 or u_ + v_ > 1:          # outside: clamp onto the nearest edge
                cands = []
                for p0, p1 in ((a, b), (b, c), (c, a)):
                    e = p1 - p0; s = np.clip((x - p0) @ e / max(e @ e, 1e-30), 0, 1); cands.append(p0 + s * e)
                q = min(cands, key=lambda q_: np.linalg.norm(x - q_))
            else:
                q = a + u_ * ab + v_ * ac
            d = np.linalg.norm(x - q)
            if best is None or d < best[0]: best = (d, q)
        out[k] = best[1]
    return out


def untangle(G, i0, i1, sigma=2.0, iters=3, keep_cols=(0,), verbose=True):
    """(30 Nov) the columns' jitter ALONG the surface (station to station) removed: each column smoothed along the
    stations (Gaussian, sigma in stations) and every node projected back onto the grid's own surface (its triangles)
    - the shape stays, the parametrisation becomes smooth (FreeCAD interpolates every node exactly: jittery columns
    rang as isophote noise although the raw grid's shading was fair)"""
    import flare_build as FB
    P0, F0 = FB.grid_mesh(G); T = P0[F0]
    G2 = G.copy(); ii = np.arange(len(G))
    lo, hi = max(i0 - 3 * int(sigma + 1), 1), min(i1, len(G) - 1)
    W = np.exp(-0.5 * ((ii[lo:hi, None] - ii[None, :]) / sigma) ** 2)
    W[:, :] *= 1.0; W /= W.sum(1, keepdims=True)
    fade = np.clip((ii[lo:hi] - (i0 - 3 * sigma)) / (3 * sigma), 0, 1)        # in from the region's rear edge
    for _ in range(iters):
        S = np.einsum('ij,jcd->icd', W, G2)
        new = G2[lo:hi] * (1 - fade[:, None, None]) + S * fade[:, None, None]
        for c in keep_cols: new[:, c] = G2[lo:hi, c]
        sh = new.shape; new = closest_on_tris(new.reshape(-1, 3), T).reshape(sh)
        for c in keep_cols: new[:, c] = G2[lo:hi, c]
        G2[lo:hi] = new
    if verbose:
        mv = np.linalg.norm(G2 - G, axis=-1) * 1e3
        print(f'untangle: stations {lo}..{hi - 1}, nodes moved along the surface median {np.median(mv[lo:hi]):.2f} max {mv.max():.2f} mm', flush=True)
    return G2


def smooth_ls(G, i0, i1, mu, mv, lam=0.02, keep_cols=(0,), back=6, verbose=True):
    """(30 Nov) the grid's region (stations i0-back .. i1-1, every column) replaced by a least-squares tensor cubic
    B-spline through its nodes (mu x mv controls over (station index, column index), second differences of the
    controls weighted lam): node jitter in every direction smoothed out, the shape kept. Held: the kept columns
    (heavy weight) and the first `back` stations (blend: weight 1 -> 0 of the smoothed grid)"""
    import panel_fit as PF
    lo = max(i0 - back, 0); R = G[lo:i1]; ns, nc = R.shape[:2]
    Bu = PF.basis(np.arange(ns, dtype=float), PF.knots(mu, 0, ns - 1), mu); Bv = PF.basis(np.arange(nc, dtype=float), PF.knots(mv, 0, nc - 1), mv)
    Bm = np.kron(Bu, Bv); w = np.ones((ns, nc))
    for c in keep_cols: w[:, c] = 30.0
    w[:2] = 30.0                                                           # the rear edge held in place
    Rg = np.r_[np.kron(PF.diff2(mu), np.eye(mv)), np.kron(np.eye(mu), PF.diff2(mv))] * lam
    A = np.r_[Bm * w.reshape(-1, 1), Rg]
    cf = np.linalg.lstsq(A, np.r_[R.reshape(-1, 3) * w.reshape(-1, 1), np.zeros((len(Rg), 3))], rcond=None)[0]
    S = (Bm @ cf).reshape(R.shape)
    f = np.clip(np.arange(ns) / max(back, 1), 0, 1)[:, None, None]        # blend in over the first `back` stations
    out = R * (1 - f) + S * f
    for c in keep_cols: out[:, c] = R[:, c]
    G2 = G.copy(); G2[lo:i1] = out
    if verbose:
        d = np.linalg.norm(out - R, axis=-1) * 1e3
        print(f'smooth: stations {lo}..{i1 - 1} x {nc} columns -> {mu} x {mv} controls; nodes moved median {np.median(d):.2f} p95 {np.percentile(d, 95):.2f} max {d.max():.2f} mm', flush=True)
    return G2


def fit_surface(G, i0, i1, kV, kF, kN, Xk, mu, mv, valid=None, pin=None, back=6, w_node=0.1, w_vert=1.0, w_norm=1.0, lam=0.02, w_tan=1.0, keep_fold=0, w_off=0.0, maxdist_n=0.0, crease_deg=0.0, grid_turn_deg=0.0,
                maxdist=0.003, verbose=True):
    """(30 Nov) the grid's region (stations i0-back .. i1-1) replaced by ONE smooth tensor cubic B-spline S(i, j) (mu x mv
    control points in 3D over station / column index), a single linear least-squares solve:
      - the grid's own nodes, weak (w_node): keeps the shape and the parametrisation
      - Kunos's vertices at their (i, j) on the grid, strong (w_vert)
      - Kunos's interpolated normals at the face's nodes: S_i . Nk = 0 and S_j . Nk = 0 (linear in the controls), w_norm
        (per node divided by the grid's step length there)
      - fairness: second differences of the controls, lam
      - held (weight 30): pin nodes (the gap-side column) and the first 2 stations; blended in over the first back stations
    Node jitter (FreeCAD's surface interpolates every node: isophote noise) and Kunos's vertex wobble both go: the shape
    follows the vertices, the shading follows the normals."""
    import panel_fit as PF
    lo = max(i0 - back, 0); R = G[lo:i1]; ns, nc = R.shape[:2]; nn_ = ns * nc
    ku, kv_ = PF.knots(mu, 0, ns - 1), PF.knots(mv, 0, nc - 1)

    def bas(t, kn, n, d=0):
        if d == 0: return PF.basis(t, kn, n)
        h = 1e-4
        return (PF.basis(t + h, kn, n) - PF.basis(t - h, kn, n)) / (2 * h)

    def design(i, j, di=0, dj=0):
        Bi = bas(i, ku, mu, di); Bj = bas(j, kv_, mv, dj)
        return (Bi[:, :, None] * Bj[:, None, :]).reshape(len(i), -1)

    ii, jj = np.meshgrid(np.arange(ns, dtype=float), np.arange(nc, dtype=float), indexing='ij'); ii, jj = ii.ravel(), jj.ravel()
    nC = mu * mv
    A_list, b_list = [], []

    def add_xyz(M, Y, w):                 # rows acting on each coordinate separately; Y (k, 3)
        w = np.broadcast_to(np.asarray(w, float), (len(M),))
        for c in range(3):
            Z = np.zeros((len(M), 3 * nC)); Z[:, c * nC:(c + 1) * nC] = M * w[:, None]; A_list.append(Z); b_list.append(Y[:, c] * w)

    # nodes (weak), held nodes (strong)
    D0 = design(ii, jj)
    hold = np.zeros((ns, nc), bool); hold[:2] = True
    if pin is not None: hold |= pin[lo:i1]
    corner = np.zeros((ns, nc), bool)
    if grid_turn_deg:
        # (30 Nov) the grid's own tight corners (its profile turns over grid_turn_deg from one column to the next: a small
        # step / lip): held as built, no normal data there - Kunos's normals are averaged round such steps and pushed
        # the fit 2.6 mm out (a fold in the bumper's top lip)
        dv = np.diff(R, axis=1); dv /= np.maximum(np.linalg.norm(dv, axis=-1, keepdims=True), 1e-12)
        tj = np.degrees(np.arccos(np.clip((dv[:, 1:] * dv[:, :-1]).sum(-1), -1, 1)))
        corner[:, 1:-1] = tj > grid_turn_deg
        c_ = corner.copy(); corner[:, :-1] |= c_[:, 1:]; corner[:, 1:] |= c_[:, :-1]     # and the nodes either side
        hold |= corner
    # nodes held ALONG the surface (w_tan: the normal rows alone are met by a shrinking surface - it collapsed) and
    # weakly along their normal (w_node: free to follow the vertices / normals); held nodes strongly in all directions
    # nodes OFF Kunos's surface (extensions past the outline, overruns under a neighbour): no data there - held along
    # their normal too (w_off), else they drifted up to 18 mm and bent the kept surface at the trim line
    Nk, dk = interp_normals(R.reshape(-1, 3), kV, kF, kN)
    nR, SuR, _ = node_normals(R); nR = nR.reshape(-1, 3); t1 = SuR.reshape(-1, 3); t1 = t1 - (t1 * nR).sum(1)[:, None] * nR
    t1 /= np.maximum(np.linalg.norm(t1, axis=1), 1e-12)[:, None]; t2 = np.cross(nR, t1)
    Rf = R.reshape(-1, 3); hw = np.where(hold.ravel(), 30.0, 1.0)
    for dvec, w0 in ((t1, w_tan), (t2, w_tan), (nR, w_node)):
        w_ = np.maximum(w0, 0) * hw if w0 > 0 else hw * 0
        w_ = np.where(hold.ravel(), 30.0, w0)
        if w_off and dvec is nR: w_ = np.where(dk >= 0.5, np.maximum(w_, w_off), w_)   # (dk 1.0 = over no Kunos triangle: outside its surface)
        A_list.append(np.concatenate([D0 * (dvec[:, c] * w_)[:, None] for c in range(3)], axis=1)); b_list.append((Rf * dvec).sum(1) * w_)
    # Kunos vertices at their grid (i, j)
    tree = cKDTree(R.reshape(-1, 3)); VI, VJ, VX = [], [], []
    for x in Xk:
        d, q = tree.query(x); i, j = divmod(int(q), nc)
        if d > 0.02: continue
        best = None
        for i_ in (i - 1, i):
            for j_ in (j - 1, j):
                if i_ < 0 or j_ < 0 or i_ + 1 >= ns or j_ + 1 >= nc: continue
                P00 = R[i_, j_]; M = np.c_[R[i_ + 1, j_] - P00, R[i_, j_ + 1] - P00]
                ab = np.linalg.lstsq(M, x - P00, rcond=None)[0]; out = max(0, -ab[0], ab[0] - 1, -ab[1], ab[1] - 1)
                if best is None or out < best[0]: best = (out, i_ + np.clip(ab[0], 0, 1), j_ + np.clip(ab[1], 0, 1))
        if best is None or best[0] > 0.3: continue
        VI.append(best[1]); VJ.append(best[2]); VX.append(x)
    VX = np.array(VX); DV = design(np.array(VI), np.array(VJ))
    add_xyz(DV, VX, w_vert)
    # normals: S_i . Nk = 0, S_j . Nk = 0 at the face's nodes (couples the coordinates)
    n0 = node_normals(R)[0].reshape(-1, 3)
    if np.median((n0 * Nk).sum(1)) < 0: n0 = -n0                # (the grid's own orientation: columns may run either way)
    use = (dk < (maxdist_n or maxdist)) & ((n0 * Nk).sum(1) > 0.5)   # maxdist_n: nodes this deep off Kunos still take its normals (they are over its surface)
    if valid is not None: use &= valid[lo:i1].ravel()
    use &= ~corner.ravel()
    if crease_deg:
        # nodes at a CREASE in Kunos's normal field (its vertex normals there are averaged across the crease - not the
        # surface's): left out of the normal rows - the angle to the next node along the columns over crease_deg
        Nk3 = Nk.reshape(ns, nc, 3); cr = np.zeros((ns, nc), bool)
        dj = np.degrees(np.arccos(np.clip((Nk3[:, 1:] * Nk3[:, :-1]).sum(-1), -1, 1))) > crease_deg
        cr[:, 1:] |= dj; cr[:, :-1] |= dj
        use &= ~cr.ravel()
    Su = np.linalg.norm(np.gradient(R, axis=0), axis=-1).ravel(); Sv = np.linalg.norm(np.gradient(R, axis=1), axis=-1).ravel()
    NU = Nk[use]
    for D_, L_ in ((design(ii[use], jj[use], di=1), Su[use]), (design(ii[use], jj[use], dj=1), Sv[use])):
        w_ = w_norm / np.maximum(L_, 1e-6)
        A_list.append(np.concatenate([D_ * (NU[:, c] * w_)[:, None] for c in range(3)], axis=1)); b_list.append(np.zeros(len(D_)))
    Rg = np.r_[np.kron(PF.diff2(mu), np.eye(mv)), np.kron(np.eye(mu), PF.diff2(mv))] * lam
    add_xyz(Rg, np.zeros((len(Rg), 3)), 1.0)
    A = np.concatenate(A_list); b = np.concatenate(b_list)
    cf = np.linalg.lstsq(A, b, rcond=None)[0]
    ev3 = lambda D_: np.stack([D_ @ cf[c * nC:(c + 1) * nC] for c in range(3)], -1)
    S = ev3(D0).reshape(R.shape)
    f = np.clip(np.arange(ns) / max(back, 1), 0, 1)[:, None, None]
    out = R * (1 - f) + S * f
    if pin is not None: out[pin[lo:i1]] = R[pin[lo:i1]]
    if grid_turn_deg: out[corner] = R[corner]
    if keep_fold:
        # the gap-side fold (the first columns: a 135 deg turn within ~3 mm) is beyond the spline's reach: the grid's own
        # nodes kept there, blended to the fit over keep_fold columns (it drifted 0.5-1 mm off Kunos along the gap edge)
        g = np.clip(np.arange(nc) / keep_fold, 0, 1)[None, :, None]; out = R * (1 - g) + out * g
    G2 = G.copy(); G2[lo:i1] = out
    if verbose:
        ev = np.linalg.norm(ev3(DV) - VX, axis=1) * 1e3
        n2 = node_normals(out)[0].reshape(-1, 3); n2 *= np.sign(np.median((n2 * Nk).sum(1))) or 1.0
        a0 = np.degrees(np.arccos(np.clip((n0 * Nk).sum(1), -1, 1)))[use]; a1 = np.degrees(np.arccos(np.clip((n2 * Nk).sum(1), -1, 1)))[use]
        mv_ = np.linalg.norm(out - R, axis=-1) * 1e3
        print(f'surface fit: {ns} x {nc} nodes -> {mu} x {mv} controls; Kunos vertices {len(VX)} off median {np.median(ev):.2f} max {ev.max():.2f} mm; '
              f'normals vs Kunos {np.median(a0):.2f}/{np.percentile(a0, 95):.1f} -> {np.median(a1):.2f}/{np.percentile(a1, 95):.1f} deg (median/p95); '
              f'nodes moved median {np.median(mv_):.2f} max {mv_.max():.2f} mm', flush=True)
    return G2
