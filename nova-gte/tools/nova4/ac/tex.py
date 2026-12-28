"""Step 2: every picture the car needs, made here (tileable surface detail, glass, paint, lamps, palette) or converted from the model's own artwork."""
import sys, os, io, struct, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from mats import *
OUT = sys.argv[1]+'/tex/'; SRC = 'D:/Claude/vauxhall_nova_gte_1989/blender/textures/nova4/'; os.makedirs(OUT, exist_ok=True); R = np.random.default_rng(1989)
def dds(name, a, fmt=None):
    """a: HxWx3/4 uint8, sides a power of two. Compressed, with every smaller size inside it"""
    a = np.asarray(a); a = np.clip(np.round(a), 0, 255).astype(np.uint8); h, w = a.shape[:2]; fmt = fmt or ('DXT5' if a.shape[2] == 4 and a[..., 3].min() < 255 else 'DXT1'); a = a if a.shape[2] == 4 else np.dstack([a, np.full((h, w), 255, np.uint8)]); im = Image.fromarray(a, 'RGBA'); data, n, W, H = b'', 0, w, h
    ch = [Image.fromarray(a[..., i]) for i in range(4)]
    while True:
        q = Image.merge('RGBA', [c.resize((W, H), Image.BOX) for c in ch]) if n else im; pw, ph = max(W, 4), max(H, 4); q = q.resize((pw, ph), Image.NEAREST) if (pw, ph) != (W, H) else q
        if fmt == 'RGBA': data += np.asarray(q.resize((W, H)))[..., [2, 1, 0, 3]].tobytes()
        else: b = io.BytesIO(); q.save(b, 'DDS', pixel_format=fmt); data += b.getvalue()[128:]
        n += 1
        if W == 1 and H == 1: break
        W, H = max(1, W//2), max(1, H//2)
    if fmt == 'RGBA': pf = struct.pack('<8I', 32, 0x41, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000); fl, ps = 0x2100F, w*4
    else: pf = struct.pack('<2I4s5I', 32, 4, fmt.encode(), 0, 0, 0, 0, 0); fl, ps = 0xA1007, max(1, w//4)*max(1, h//4)*(8 if fmt == 'DXT1' else 16)
    open(OUT+name+'.dds', 'wb').write(struct.pack('<4s7I44s', b'DDS ', 124, fl, h, w, ps, 0, n, b'\0'*44)+pf+struct.pack('<5I', 0x401008, 0, 0, 0, 0)+data)
def blur(a, s):
    f = np.fft.fft2(a); y, x = np.meshgrid(np.fft.fftfreq(a.shape[0]), np.fft.fftfreq(a.shape[1]), indexing='ij'); return np.fft.ifft2(f*np.exp(-2*(np.pi*s)**2*(x*x+y*y))).real
def noise(n, s): a = blur(R.standard_normal((n, n)), s); return (a-a.mean())/a.std()
def cells(n, k):
    """distance to the nearest and second nearest of k scattered points, wrapping round"""
    p = R.random((k, 2))*n; y, x = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); d1 = np.full((n, n), 1e9); d2 = d1.copy(); r = int(np.ceil(3.2*n/np.sqrt(k)))
    for py, px in p:
        yy = np.arange(int(py)-r, int(py)+r+1); xx = np.arange(int(px)-r, int(px)+r+1); d = np.hypot((yy-py)[:, None], (xx-px)[None]); I = np.ix_(yy % n, xx % n); a, b = d1[I], d2[I]; d2[I] = np.where(d < a, a, np.minimum(b, d)); d1[I] = np.minimum(a, d)
    return d1, d2
def nm(h, k):
    """height (pixels) to a normal picture"""
    gx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))/2*k; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))/2*k; z = np.ones_like(h); l = np.sqrt(gx*gx+gy*gy+1); return np.dstack([(-gx/l+1)*127.5, (gy/l+1)*127.5, (z/l+1)*127.5, np.full_like(h, 255)])
def flat(name, c, n=16, fmt='RGBA'): dds(name, np.tile(np.array(c, float), (n, n, 1)), fmt)
def gen():
    n = 512; H = {}
    d1, d2 = cells(n, 1500); H['grain'] = (blur(np.clip((d2-d1)/5, 0, 1), 1.0)*1.6+noise(n, 1.2)*.06, .42)                    # fine leathergrain of moulded plastic
    d1, d2 = cells(n, 700); H['leather'] = (blur(np.clip((d2-d1)/7, 0, 1)**.7, 1.2)*2.6+noise(n, 2)*.12, .55)
    H['rough'] = (noise(n, 1.4)*.45+noise(n, 4)*.6, .30); H['felt'] = (noise(n, .8)*.5+noise(n, 2.5)*.5, .30); H['velour'] = (noise(n, .9)*.45+noise(n, 2.2)*.35, .50)
    d1, d2 = cells(n, 5200); H['carpet'] = (blur(-np.minimum(d1, 6), .7)*.8+noise(n, 1.5)*.4, .8)
    y, x = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); t = 2*np.pi/32; H['weave'] = (np.sin(x*t+np.sign(np.sin(y*t))*1.2)*1.2+np.sin(y*t*2)*.7, .5)
    for k, (h, s) in H.items(): dds(k+'_nm', nm(h, s), 'DXT5')
    q = 128; y, x = np.meshgrid(np.arange(q), np.arange(q), indexing='ij'); t = lambda v, p: np.abs((v/p) % 1-.5)*2; dds('prism_nm', nm((t(x, 16)+t(y, 16))*6., .55), 'DXT5'); dds('flute_nm', nm(np.sin(x*2*np.pi/16)*2.2, .55), 'DXT5')      # lamp lens patterns, eight to a tile
    flat('flat_nm', (128, 128, 255, 255)); flat('white', (255, 255, 255, 255)); flat('black', (0, 0, 0, 255))
    for k, (c, nk, tile, sh, mot) in NM.items():
        c = np.array(rgb(c), float); f = np.ones((256, 256))
        if nk and mot: h = np.asarray(Image.fromarray(H[nk][0].astype('f')).resize((256, 256), Image.BOX)); h = (h-h.mean())/h.std(); f = np.clip(1+mot*h+mot*.5*noise(256, 9), .3, 1.9)
        q_ = c*f[..., None]; q_ = q_ if f.std() else q_[:16, :16]; dds('M_'+k, np.dstack([q_, np.full(q_.shape[:2], 255.)]), 'RGBA' if c.max() < 90 else 'DXT1')
    a, b = np.zeros((256, 256, 4)), np.zeros((256, 256, 4)); a[..., 3] = b[..., 3] = 255
    for i, (k, (c, s)) in enumerate(PAL.items()): y0, x0 = i//16*16, i % 16*16; a[y0:y0+16, x0:x0+16, :3] = rgb(c); b[y0:y0+16, x0:x0+16, :3] = np.array(P[s])*255
    a = a.repeat(2, 0).repeat(2, 1); b = b.repeat(2, 0).repeat(2, 1); dds('palette', a, 'RGBA'); dds('palette_maps', b, 'RGBA')
def pics():
    for k, (f, al, _) in PIC.items():
        im = Image.open(SRC+f+'.png').convert('RGB'); w, h = im.size; p2 = lambda v, m: min(m, 2**int(np.ceil(np.log2(v)-.25))); W, H = p2(w, 4096), p2(h, 2048); q = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(float); dk = q.max(2) < 48; q[dk] = (np.round(q[dk].mean(1)/8.23)*8.23)[:, None]; dds('T_'+k, q); print(k, (w, h), '->', (W, H))
    for f in sorted(os.listdir(SRC)):
        if f.startswith('ic_'): im = Image.open(SRC+f).convert('RGBA'); w, h = im.size; s = lambda v: max(64, min(512, 2**round(np.log2(v)))); a = np.asarray(im.resize((s(w), s(h)), Image.LANCZOS)).astype(float); a[..., :3] = np.where(a[..., 3:] < 8, 225, a[..., :3]); dds('T_'+f[:-4], a, 'DXT5')
def car():
    n = 512; fl = np.clip(noise(n, .55)-1.35, 0, 1.6)/1.6; a = np.dstack([232+10*np.clip(noise(n, .6), -1, 1)]*3+[46+209*fl]); dds('metal_detail', a, 'DXT5'); flat('paint_maps', (219, 255, 213, 255))
    s = Image.open(SRC+'stripe.png').size; print('stripe', s)
    for k, c in (('gunmetal_grey', (58, 66, 74)),): flat('Nova_Skin', (*c, 0), 64, 'RGBA')                             # alpha 0 = metallic flake shows everywhere
    # road dust, broken up by noise
    m = 1024; g = noise(m, 3)*.35+noise(m, 24)*.65; a = np.zeros((m, m, 4)); a[..., :3] = (112, 100, 84); a[..., 3] = np.clip(70+26*g, 0, 255); dds('Nova_Dust', a, 'DXT5'); damage()
    # glass seen from outside: dark green tint, more of it towards the shade band of the windscreen
    flat('glass_side', (12, 20, 17, 88)); flat('glass_roof', (8, 10, 10, 190)); flat('glass_dial', (6, 6, 7, 10)); flat('glass_lamp', (200, 206, 210, 18))
    v = np.linspace(1, 0, 256); b = np.clip((v-.74)/.13, 0, 1); b = b*b*(3-2*b); a = np.zeros((256, 32, 4)); a[..., :3] = (np.array([12, 20, 17])*(1-b[:, None])+np.array([10, 34, 44])*b[:, None])[:, None]; a[..., 3] = (66+84*b)[:, None]; dds('glass_screen', a, 'RGBA')
    # the same glass from the driver's seat: faint film and dust that the low sun picks up, plus the shade band
    m = 1024; w = blur(R.standard_normal((m, m))*(R.random((m, m)) > .55), .7); w = np.clip(w/w.std()-1.2, 0, 3)/3; film = np.clip(6+3*noise(m, 40)+2*noise(m, 8), 2, 14)+w*26; v = np.linspace(1, 0, m); b = np.clip((v-.74)/.13, 0, 1); b = b*b*(3-2*b); a = np.zeros((m, m, 4)); a[..., :3] = 170*(1-b[:, None, None])+np.array([26, 74, 92])*b[:, None, None]; a[..., 3] = film+(96*b)[:, None]; dds('glass_screen_in', a, 'DXT5'); a[..., :3] = 170; a[..., 3] = film*.8; dds('glass_side_in', a, 'DXT5')
    # lamps: coloured lens bodies with their moulded prisms, reflector, white reversing lens
    q = 128; y, x = np.meshgrid(np.arange(q), np.arange(q), indexing='ij'); t = lambda v, p: np.abs((v/p) % 1-.5)*2; k = .80+.28*(t(x, 16)+t(y, 16))/2
    for n_, c in (('red', (150, 8, 10)), ('reflex', (120, 6, 9)), ('amber', (214, 104, 8)), ('orange', (216, 82, 6)), ('clear', (186, 188, 186))): dds('L_'+n_, np.array(c)*k[..., None], 'DXT1')
    flat('L_chrome', (176, 180, 184, 255)); flat('L_bulb', (240, 236, 224, 255)); flat('mirror', (128, 130, 134, 255)); dds('L_flute', np.dstack([np.array((214, 220, 224))*(.8+.2*np.sin(x*2*np.pi/16))[..., None], 62+34*np.sin(x*2*np.pi/16)]), 'DXT5')
    # tyre: near-black rubber with a little speckle; the dirty layer is dry road dust
    g = 1+.10*noise(256, .8)+.05*noise(256, 6); dds('tyre', np.dstack([np.array((27, 27, 28))*g[..., None], np.full((256, 256), 255.)]), 'RGBA'); a = np.zeros((256, 256, 4)); a[..., :3] = np.array((92, 84, 72))*(1+.12*noise(256, 2))[..., None]; a[..., 3] = np.clip(120+50*noise(256, 5), 0, 255); dds('tyre_dirt', a, 'DXT5')
    g = 1+.05*noise(256, 1.); dds('alloy', np.array((132, 135, 138))*g[..., None], 'DXT1'); flat('alloy_maps', (150, 150, 120, 255)); dds('alloy_dark', np.array((62, 64, 66))*g[..., None], 'DXT1')
def damage():
    """scrapes and creases laid out on the skin picture (see skin_uv in build.py): left side, right side, top, front, rear"""
    from PIL import ImageDraw; m = 2048; S = m/4096*780; sc = 2; im = Image.new('L', (m*sc, m*sc)); d = ImageDraw.Draw(im); pr = Image.new('L', (m*sc, m*sc)); dp = ImageDraw.Draw(pr); px = lambda v: v*S*sc
    def scrape(x, y, L, n, w, ang=0., col=(90, 240)):
        for _ in range(n): a = ang+R.normal(0, .035); q = L*R.uniform(.3, 1); x0, y0 = x+R.normal(0, .3)*(L-q), y+R.normal(0, w); d.line([px(x0), px(y0), px(x0+q*np.cos(a)), px(y0+q*np.sin(a))], fill=int(R.integers(*col)), width=int(R.choice([1, 1, 1, 2, 2, 3])))
    h = 1.42; rows = {'side': (0., 1.22), 'top': 2.44}
    for off in (0., 1.22):                                                                                # along the flanks, worst at bumper and arch height and towards the ends
        for _ in range(46): z = float(np.clip(R.normal(.56, .13), .25, .95)); x = R.choice([R.uniform(.05, .7), R.uniform(2.9, 3.5), R.uniform(.4, 3.1)]); scrape(x, off+h-z, R.gamma(2, .16), int(R.integers(5, 16)), .012)
    for _ in range(26): scrape(R.choice([R.uniform(.05, .5), R.uniform(3.1, 3.5)]), 2.44+.83+R.uniform(-.7, .7), R.gamma(2, .06), int(R.integers(3, 9)), .02, R.normal(0, .6))
    for off in (0., 1.75):                                                                                # front and rear: thickest on the bumper and its corners
        for _ in range(120): z = float(np.clip(R.normal(.50, .10), .30, .85)); x = float(np.clip(R.choice([R.normal(.2, .16), R.normal(1.5, .16), R.uniform(.1, 1.6)]), .03, 1.66)); scrape(off+x, 4.12+h-z, R.gamma(2, .09), int(R.integers(6, 16)), .010, R.normal(0, .10))
    l = np.asarray(im.resize((m, m), Image.BOX)).astype(float); under = np.clip(blur(l, 5.)*2.2-14, 0, 150); a = np.zeros((m, m, 4)); t = np.clip(l/170, 0, 1)[..., None]; a[..., :3] = np.array((74, 72, 69))*(1-t)+np.array((186, 186, 184))*t; a[..., 3] = np.clip(np.maximum(l, under*.8), 0, 255); dds('Nova_Damage', a, 'DXT5')
    # light creasing for the shader; the real dents are made by the damage script
    f = noise(m, 14)*2.6+np.abs(noise(m, 26))*-7.; dds('Nova_DamageNM', nm(blur(f, 1.6), .55), 'DXT5')
    # which crash zone each spot belongs to: red left, green rear, blue right, alpha front (read off the abarth500)
    q = 512; k = q/4096*780; a = np.zeros((q, q, 4)); y, x = np.meshgrid(np.arange(q)/k, np.arange(q)/k, indexing='ij'); fr = lambda t: np.clip((t-.0)/1., 0, 1)
    for lo, along in ((0., x), (1.22, 3.72-x)): r = (y >= lo) & (y < lo+1.22); L = along; a[r, 3 if 0 else 0] = 0; c = 0 if lo == 0 else 2; mid = np.clip(np.minimum((L-.02)/.1, (3.70-L)/.1), 0, 1); a[r, c] = 255*mid[r]; a[r, 3] = np.maximum(a[r, 3], 255*np.clip((.85-L)/.3, 0, 1)[r]); a[r, 1] = 255*np.clip((L-2.85)/.3, 0, 1)[r]
    r = (y >= 2.44) & (y < 4.12); a[r, 3] = 255*np.clip((1.15-x)/.3, 0, 1)[r]; a[r, 1] = 255*np.clip((x-3.05)/.3, 0, 1)[r]; r = y >= 4.12; a[r & (x < 1.72), 3] = 255; a[r & (x >= 1.72), 1] = 255      # a corner hit may be booked to the side or to the end, so the corners belong to both
    a[r & (x < 1.72), 0] = 255*np.clip((.68-x)/.3, 0, 1)[r & (x < 1.72)]; a[r & (x < 1.72), 2] = 255*np.clip((x-1.02)/.3, 0, 1)[r & (x < 1.72)]; a[r & (x >= 1.72), 2] = 255*np.clip((2.43-x)/.3, 0, 1)[r & (x >= 1.72)]; a[r & (x >= 1.72), 0] = 255*np.clip((x-2.77)/.3, 0, 1)[r & (x >= 1.72)]
    r = (y >= 2.44) & (y < 4.12) & (x < 1.15); a[r, 0] = 255*np.clip((y-3.62)/.2, 0, 1)[r]; a[r, 2] = 255*np.clip((2.92-y)/.2, 0, 1)[r]; dds('Nova_DamageMask', a, 'RGBA')
    # laminated windscreen: a star where the head or a bonnet edge hit, then cracks across the whole screen; and crumbs of toughened glass
    def web(name, centres, runs):
        n = 1024; im = Image.new('L', (n*2, n*2)); d = ImageDraw.Draw(im); N = 2*n
        for cx, cy, size in centres:
            arms = int(R.integers(15, 21)); th = np.sort(R.random(arms)*2*np.pi); rad = [size*R.uniform(.5, 1.25) for _ in th]; pts = []
            for a_, r_ in zip(th, rad):
                p = [(cx, cy)]; b_ = a_
                for s_ in np.linspace(0, r_, 14)[1:]: b_ += R.normal(0, .06); p.append((p[-1][0]+r_/13*np.cos(b_), p[-1][1]+r_/13*np.sin(b_)*1.9))
                pts.append(p); d.line([(u*N, v*N) for u, v in p], fill=235, width=3)
            for ring in range(1, 9):
                for i in range(arms):
                    if ring < min(len(pts[i]), 13) and R.random() < .9-.07*ring: p, q = pts[i][ring], pts[(i+1) % arms][ring]; d.line([(p[0]*N, p[1]*N), ((p[0]+q[0])/2*N+R.normal(0, 5), (p[1]+q[1])/2*N+R.normal(0, 5)), (q[0]*N, q[1]*N)], fill=int(R.integers(130, 215)), width=2)
            d.ellipse([(cx-.012)*N, (cy-.02)*N, (cx+.012)*N, (cy+.02)*N], fill=200)
        for _ in range(runs):
            x, y = R.random(2); b_ = R.random()*2*np.pi; p = [(x, y)]
            for _ in range(int(R.integers(16, 44))): b_ += R.normal(0, .16); x += .022*np.cos(b_); y += .034*np.sin(b_); p.append((x, y))
            d.line([(u*N, v*N) for u, v in p], fill=int(R.integers(150, 235)), width=2)
        l = np.asarray(im.resize((n, n), Image.BOX)).astype(float); a = np.zeros((n, n, 4)); a[..., :3] = 196; a[..., 3] = np.clip(l+blur(l, 3.)*.35, 0, 235); dds(name, a[::-1] if 0 else a, 'DXT5')
    web('crack', [(.27, .55, .24)], 2); web('crack2', [(.27, .52, .34), (.68, .60, .30)], 26)
    n = 256; d1, d2 = cells(n, 620); e = np.clip(1-(d2-d1)/2.2, 0, 1); a = np.zeros((n, n, 4)); a[..., :3] = 150+80*e[..., None]; a[..., 3] = 70+150*e; dds('shards', a, 'DXT5')
if __name__ == '__main__':
    gen(); pics(); car(); print(len(os.listdir(OUT)), 'pictures', round(sum(os.path.getsize(OUT+f) for f in os.listdir(OUT))/1e6, 1), 'MB')
