"""Vector vocabulary. Everything is drawn as sand thickness: P(1) lays sand down, P(0) scrapes it off."""
import json, math, os, random
import numpy as np, skia, uharfbuzz as hb
from HersheyFonts import HersheyFonts
R = os.path.join(os.path.dirname(__file__), '..')
sin, cos, pi, tau = math.sin, math.cos, math.pi, math.tau
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def lerp(a, b, k): return a + (b - a) * k
def ss(a, b, x): k = clamp((x - a) / (b - a)) if b != a else float(x >= a); return k * k * (3 - 2 * k)
def out(a, b, x): k = clamp((x - a) / (b - a)); return 1 - (1 - k) ** 3
def back(a, b, x): k = clamp((x - a) / (b - a)) - 1; return 1 + 2.7 * k ** 3 + 1.7 * k * k
def twos(t, n=12): return math.floor(t * n + 1e-6) / n
def rnd(*a): return random.Random(hash(tuple(round(float(x), 4) for x in a))).random()
def P(v=1., w=0, a=1., col=None, blur=0, cap=True, mode=None):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(skia.Color4f(*(col or (v, v, v)), a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join)
    if w and cap: p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode: p.setBlendMode(mode)
    return p
def poly(pts, close=False):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def smooth(pts, close=False):
    n = len(pts); p = skia.Path(); g = (lambda i: pts[i % n]) if close else (lambda i: pts[min(max(i, 0), n - 1)])
    p.moveTo(*pts[0])
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
    if close: p.close()
    return p
class at:
    """with at(canvas, x, y, scale, rot): ..."""
    def __init__(s, c, x=0, y=0, sc=1, rot=0, sy=None): s.c, s.v = c, (x, y, sc, rot, sy)
    def __enter__(s):
        x, y, sc, r, sy = s.v; s.c.save(); s.c.translate(x, y); r and s.c.rotate(r); s.c.scale(sc, sc if sy is None else sy); return s.c
    def __exit__(s, *a): s.c.restore()
# ---------------------------------------------------------------- type
F = {}
FILES = dict(play='/System/Library/Fonts/Supplemental/SuperClarendon.ttc', heb='/Library/Fonts/AdobeHebrew-Bold.otf', hebr='/Library/Fonts/AdobeHebrew-Regular.otf',
             cas='/Library/Fonts/ACaslonPro-Italic.otf', casr='/Library/Fonts/ACaslonPro-Regular.otf', eng='/System/Library/Fonts/Supplemental/Academy Engraved LET Fonts.ttf')
def face(n):
    if n not in F:
        if n == 'play': F[n] = skia.Typeface.MakeFromName('Superclarendon', skia.FontStyle(900, 5, skia.FontStyle.kUpright_Slant))
        else: F[n] = skia.Typeface.MakeFromFile(FILES[n])
    return F[n]
def font(n, size): f = skia.Font(face(n), size); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def width(s, n, size): return font(n, size).measureText(s)
def text(c, s, x, y, size, n='play', p=None, align=0., rot=0, sc=1):
    f = font(n, size); w = f.measureText(s)
    with at(c, x, y, sc, rot): c.drawString(s, -w * align, 0, f, p or P(1))
    return w
def fit(c, s, x, y, w, n='play', p=None, maxsize=900):
    """centred on x, sized to width w, baseline y; returns size"""
    sz = min(maxsize, 100 * w / max(1, width(s, n, 100))); text(c, s, x, y, sz, n, p, .5); return sz
_hb = {}
def heb_path(s, size, n='heb'):
    """shaped RTL outline, origin at left of baseline -> (path, advance)"""
    if n not in _hb: _hb[n] = hb.Font(hb.Face(hb.Blob.from_file_path(FILES[n])))
    f = _hb[n]; b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(f, b)
    k = size / f.face.upem; sf = font(n, size); p = skia.Path(); x = 0
    for i, q in zip(b.glyph_infos, b.glyph_positions):
        g = sf.getPath(i.codepoint)
        if g: p.addPath(g, x + q.x_offset * k, -q.y_offset * k)
        x += q.x_advance * k
    return p, x
def heb(c, s, x, y, size, p=None, align=.5, n='heb'):
    q, w = heb_path(s, size, n); c.save(); c.translate(x - w * align, y); c.drawPath(q, p or P(1)); c.restore(); return w
# single-stroke lettering, traced by a finger in the sand
_h = {}
def strokes(s, n='scripts'):
    if (s, n) not in _h:
        if s != 'H': strokes('H', n)
        h = HersheyFonts(); h.load_default_font(n); st = [list(q) for q in h.strokes_for_text(s)]
        xs = [a[0] for q in st for a in q] or [0]; base = max(a[1] for q in st for a in q) if s == 'H' else _h['H', n][2]; _h[s, n] = [np.array(q, float) - [min(xs), base] for q in st], max(xs) - min(xs), base
    return _h[s, n]
def finger(c, s, x, y, size, k=1., w=None, n='scripts', v=0., align=.5, ridge=0., jit=0):
    """write s with progress k (0..1); size ~ cap height; groove of value v with optional ridge"""
    st, W, _ = strokes(s, n); sc = size / 21; w = w or size * .13
    L = [np.r_[0, np.hypot(*np.diff(q, axis=0).T).cumsum()] if len(q) > 1 else np.array([0.]) for q in st]
    left = sum(l[-1] for l in L) * clamp(k); tip = None; path = skia.Path(); ox = x - W * sc * align
    for q, l in zip(st, L):
        if left <= 0: break
        pts = []
        for i, a in enumerate(q):
            if l[i] <= left: pts.append(a)
            else: u = (left - l[i-1]) / (l[i] - l[i-1]); pts.append(q[i-1] + (a - q[i-1]) * u); break
        left -= l[-1]
        pts = [(ox + a[0] * sc + jit * (rnd(a[0], a[1], jit) - .5), y + a[1] * sc) for a in pts]; tip = pts[-1]
        if len(pts) > 1: path.addPath(smooth(pts) if len(pts) > 2 else poly(pts))
    if ridge: c.drawPath(path, P(ridge, w * 2.1, blur=w * .3))
    c.drawPath(path, P(v, w)); return tip, W * sc
# ---------------------------------------------------------------- timing
PH = json.load(open(f'{R}/timing/words.json'))
SHOW = {'camera': 'cam’ra', 'shaydeem': 'sheydim'}
_A = np.load(f'{R}/build/features.npz')
AUD = {k: _A[k] for k in _A.files}
def au(k, t): a = AUD[k]; i = t * 24; j = int(clamp(i, 0, len(a) - 2)); return float(lerp(a[j], a[j + 1], clamp(i - j)))
def onsets(k, a, b, thr=.35):
    return [float(x) for x in AUD[k + '_onsets'] if a <= x < b and max(au(k + '_on', x), au(k + '_on', x + .04)) > thr]
def since(ts, t):
    """(index, seconds) since last event"""
    i = -1
    for j, x in enumerate(ts):
        if x <= t: i = j
    return i, (t - ts[i] if i >= 0 else 99)
def ws(i): return PH[i]['words']
def said(i, j=0): return ws(i)[j]['s']
def caption(c, i, t, x=960, y=1000, size=64, v=0., maxw=1700, n='play', lead=1.15, sub=None, hold=99, col=None):
    """words of phrase i (or slice) set in the ground, each scraped as it is sung"""
    w = ws(i)[sub] if sub else ws(i); f = font(n, size); sp = size * .32; rows = [[]]; tot = 0
    for q in w:
        s = SHOW.get(q['w'], q['w']); a = f.measureText(s)
        if tot + a > maxw and rows[-1]: rows.append([]); tot = 0
        rows[-1].append((s, a, q)); tot += a + sp
    y -= (len(rows) - 1) * size * lead
    for r in rows:
        cx = x - (sum(a for _, a, _ in r) + sp * (len(r) - 1)) / 2
        for s, a, q in r:
            d = t - q['s'] + .04
            if 0 <= d < hold: k = 1 + .35 * (1 - out(0, .14, d)); text(c, s, cx + a / 2, y, size, n, P(v, col=col), .5, sc=k)
            cx += a + sp
        y += size * lead
# ---------------------------------------------------------------- cast
def beam_I(c, x, y, h, w, v=0., serif=2.4, th=None, rot=0, a=1):
    """the letter I: pupil, shutter, crack, door"""
    th = th or max(4, w * .55)
    with at(c, x, y, 1, rot):
        p = P(v, a=a); c.drawRect(skia.Rect.MakeLTRB(-w/2, -h/2, w/2, h/2), p)
        if serif > 1:
            for s in (-1, 1): c.drawRect(skia.Rect.MakeXYWH(-w*serif/2, s*h/2 - th/2, w*serif, th), p)
def eye(c, x, y, r, look=(0, 0), blink=0., slit=.16, bg=1., serif=2.6):
    with at(c, x, y, 1, 0, max(.06, 1 - blink)):
        c.drawCircle(0, 0, r * 1.18, P(bg)); c.drawCircle(0, 0, r, P(0)); c.drawCircle(look[0]*r*.16, look[1]*r*.16, r * .8, P(1))
        c.drawCircle(look[0]*r*.2, look[1]*r*.2, r * .62, P(0, r * .035))
        beam_I(c, look[0]*r*.3, look[1]*r*.3, r * .86, r * slit * 1.2, 0, serif if slit < .4 else 1.4)
def foot(c, x, y, s, side=1, v=1., lift=0, w=.16):
    """rooster foot seen from the front, heel at x,y"""
    for a, l in ((-52, .9), (0, 1.1), (52, .9)):
        r = math.radians(90 + a * (1 - .4 * lift)); q = (x + cos(r) * s * l, y + sin(r) * s * l * .55)
        c.drawPath(poly([(x, y), q]), P(v, s * w)); c.drawPath(poly([q, (q[0] + cos(r) * s * .22, q[1] + sin(r) * s * .3)]), P(v, s * w * .5))
def print_(c, x, y, s, rot=0, v=0., w=.17, ridge=0):
    """rooster footprint in plan: three toes forward (up), one spur back"""
    with at(c, x, y, s, rot):
        for pas in ((ridge, 2.3), (v, 1)) if ridge else ((v, 1),):
            for a, l in ((-42, 1), (0, 1.22), (42, 1), (180, .55)):
                r = math.radians(a - 90); u = (cos(r), sin(r))
                c.drawPath(smooth([(0, 0), (u[0]*l*.5 + u[1]*.05, u[1]*l*.5 - u[0]*.05), (u[0]*l, u[1]*l)]), P(pas[0], w * pas[1]))
                c.drawPath(poly([(u[0]*l, u[1]*l), (u[0]*l*1.16, u[1]*l*1.16)]), P(pas[0], w * .45 * pas[1]))
def grin(c, x, y, w, open_=.3, teeth=9, curve=.35, bg=1.):
    h = w * (.1 + .55 * open_); n = 14
    up = [(x + w * (i / n - .5), y - curve * w * .5 * (2 * abs(i / n - .5)) ** 2) for i in range(n + 1)]
    lo = [(a, b + h * (1 - (2 * abs(i / n - .5)) ** 2.4)) for i, (a, b) in enumerate(up)]
    q = smooth(up); [q.lineTo(*z) for z in lo[::-1]]; q.close(); c.drawPath(q, P(0)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for i in range(1, teeth): xx = x + w * (i / teeth - .5); c.drawLine(xx, y - w, xx, y + w, P(1, w * .016))
    if open_ > .22:
        m = [(a, lerp(b, d, .5)) for (a, b), (_, d) in zip(up, lo)]; hh = h * (open_ - .15) * .75
        q2 = smooth([(a, b - hh * (1 - (2*abs(i/n-.5))**2)) for i, (a, b) in enumerate(m)] + [(a, b + hh * (1 - (2*abs(i/n-.5))**2)) for i, (a, b) in list(enumerate(m))[::-1]], True); c.drawPath(q2, P(1))
    else: c.drawPath(smooth([(a, lerp(b, d, .5)) for (a, b), (_, d) in zip(up, lo)]), P(1, w * .016))
    c.restore()
def shed(c, x, y, sc=1., t=0., mouth=.2, look=(0, 0), blink=0., arms=(20, 20), flap=0., squash=0., step=0., kind=0, chain=0, slit=.16, rot=0, hair=1., detail=1, eyes=None):
    """the spirit, feet at (x, y), about 640 units tall"""
    r = random.Random(kind * 7 + 1); bw = [150, 120, 185, 105][kind % 4]; bh = [330, 390, 270, 430][kind % 4]; ne = eyes or [2, 1, 3, 2][kind % 4]
    with at(c, x, y, sc * (1 + squash * .25), rot, sc * (1 - squash * .3)):
        lg = 110; top = -lg - bh
        for s in (-1, 1):
            up = max(0, sin(step + (0 if s < 0 else pi))) * 60; fx = s * bw * .48
            c.drawPath(smooth([(fx * .8, -lg - 20), (fx + s * 14, -lg * .5 - up * .7), (fx, -26 - up)]), P(1, 17)); foot(c, fx, -28 - up, 62, s, lift=min(1, up / 40))
            if chain: c.drawCircle(fx, -58, 17, P(1, 9)); c.drawPath(smooth([(fx, -45), (fx * .5, -18 + 6 * sin(t * 3)), (0, -30)]), P(1, 7))
        for s in (-1, 1):  # wings: a comb of feathers
            for i in range(6):
                a = math.radians(-58 + i * 21 - flap * 38 * (1 - i * .1)); l = 235 - i * 19; bx, by = s * bw * .8, top + 125 + i * 17
                e = (bx + s * cos(a) * l, by + sin(a) * l); m = (bx + s * cos(a - .22) * l * .55, by + sin(a - .22) * l * .55)
                c.drawPath(smooth([(bx, by), m, e]), P(1, 27 - i * 2)); detail and c.drawPath(smooth([(lerp(bx, m[0], .5), lerp(by, m[1], .5)), m, (lerp(m[0], e[0], .8), lerp(m[1], e[1], .8))]), P(0, 3))
        for i in range(15):  # hair: wild written lines
            a = pi + (i + .5) / 15 * pi; l = (95 + 60 * r.random()) * hair; bx, by = cos(a) * bw * .78, top + 74 + sin(a) * 88
            c.drawPath(smooth([(bx + cos(a) * l * u + sin(u * 7 + t * 5 + i) * 13 * u, by + sin(a) * l * u + cos(u * 6 + t * 4 + i * 2) * 9 * u) for u in (0, .25, .5, .75, 1)]), P(1, 10 - 3 * r.random()))
        body = smooth([(-bw * .8, top + 60), (-bw * .45, top - 8), (0, top - 22), (bw * .45, top - 8), (bw * .8, top + 60), (bw * .92, top + bh * .5), (bw * .98, -lg - 40), (bw * .5, -lg + 8), (0, -lg + 14), (-bw * .5, -lg + 8), (-bw * .98, -lg - 40), (-bw * .92, top + bh * .5)], True)
        c.drawPath(body, P(1))
        if detail:
            c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
            for j in range(12):
                yy = top + 232 + j * 27
                for i in range(-6, 7): xx = (i + .5 * (j % 2)) * 34; c.drawArc(skia.Rect.MakeXYWH(xx - 15, yy - 15, 30, 30), 15, 150, False, P(0, 3.2))
            c.restore()
        for s, an in zip((-1, 1), arms):  # arms
            a = math.radians(-an); sx, sy = s * bw * .84, top + 200; ex, ey = sx + s * 78 * cos(a * .4), sy + 38 + 78 * sin(a * .6); hx, hy = ex + s * 74 * cos(a), ey + 86 * sin(a)
            c.drawPath(smooth([(sx - s * 20, sy), (ex, ey), (hx, hy)]), P(1, 20))
            for k in (-36, 0, 36): b = a + math.radians(k); c.drawPath(poly([(hx, hy), (hx + s * cos(b) * 32, hy + sin(b) * 32)]), P(1, 9))
        er = {1: 78, 2: 56, 3: 44}[ne]; ex = {1: [0], 2: [-60, 60], 3: [-88, 0, 88]}[ne]; ex = [q * min(1, bw / 130) for q in ex]
        if ne == 2: er = min(er, bw * .4)
        for i, q in enumerate(ex): eye(c, q, top + 88 - (18 if ne == 3 and i == 1 else 0), er, look, blink, slit)
        grin(c, 0, top + 172, bw * 1.15, mouth)
def hatted(c, x, y, sc=1., kind=0, t=0., mouth=0., look=0., rot=0, face_on=1., lean=0):
    """a respectable person; the face is bare light. y = bottom of the coat"""
    with at(c, x, y, sc, rot):
        w = [120, 150, 110, 135, 128][kind % 5]; hy = -330
        c.drawPath(smooth([(-w - 10, 10), (-w * .95, -150), (-w * .5, -232), (0, -246), (w * .5, -232), (w * .95, -150), (w + 10, 10)]), P(1))
        c.drawPath(poly([(-34, -238), (0, -150), (34, -238)], True), P(0)); c.drawPath(poly([(-9, -222), (9, -222), (13, -120), (0, -104), (-13, -120)], True), P(1))
        if kind % 5 == 4: [c.drawCircle(0, -80 + i * 34, 5, P(0)) for i in range(3)]
        with at(c, lean, hy, 1, lean * .1):
            c.drawOval(skia.Rect.MakeLTRB(-73, -88, 73, 104), P(1)); face_on and c.drawOval(skia.Rect.MakeLTRB(-60, -76, 60, 92), P(1 - face_on))
            for s in (-1, 1): c.drawCircle(s * 24 + look * 12, -12, 6.5, P(1)); c.drawPath(smooth([(s*12 + look*12, -34 - mouth*10), (s*25 + look*12, -40 - mouth*14), (s*38 + look*12, -32 - mouth*10)]), P(1, 6))
            c.drawPath(smooth([(look*14, -8), (look*22 + 5, 16), (look*14 - 3, 20)]), P(1, 5))
            my = 48; c.drawOval(skia.Rect.MakeLTRB(-17 + look*10, my - 3 - mouth * 6, 17 + look*10, my + 4 + mouth * 26), P(1))
            k = kind % 5
            if k in (0, 3): [c.drawPath(smooth([(look*10, 30), (s*22 + look*10, 24), (s*46 + look*10, 36 - 14 * (k == 3))]), P(1, 14 if k == 0 else 9)) for s in (-1, 1)]
            if k == 4: c.drawPath(smooth([(-60, 10), (-52, 86), (0, 128), (52, 86), (60, 10), (30, 62), (0, 74), (-30, 62)], True), P(1)); c.drawOval(skia.Rect.MakeLTRB(-13, my - 2, 13, my + 4 + mouth * 20), P(0))
            if k == 1: c.drawCircle(24 + look*12, -12, 20, P(1, 5)); c.drawPath(smooth([(44 + look*12, -4), (60, 60), (48, 150)]), P(1, 3))
            if k == 0: c.drawRect(skia.Rect.MakeLTRB(-62, -215, 62, -60), P(1)); c.drawRoundRect(skia.Rect.MakeLTRB(-104, -72, 104, -52), 9, 9, P(1)); c.drawRect(skia.Rect.MakeLTRB(-62, -96, 62, -88), P(0))
            elif k in (1, 4): c.drawPath(smooth([(-112, -40), (-78, -66), (-70, -120), (-30, -162), (30, -162), (70, -120), (78, -66), (112, -40), (0, -62)], True), P(1)); c.drawPath(smooth([(-72, -78), (0, -92), (72, -78)]), P(0, 5)); c.drawCircle(0, -166, 9, P(1))
            elif k == 2: c.drawPath(smooth([(-66, 60), (-92, -20), (-70, -110), (0, -140), (70, -110), (92, -20), (66, 60), (62, -30), (30, -72), (-30, -72), (-62, -30)], True), P(1)); [c.drawCircle(-50 + i * 25, -128 + abs(i - 2) * 9, 15, P(1)) for i in range(5)]
            elif k == 3: c.drawPath(smooth([(-68, -58), (-60, -120), (0, -142), (60, -120), (68, -58)]), P(1)); c.drawRoundRect(skia.Rect.MakeLTRB(-96, -68, 96, -52), 8, 8, P(1))
def camera(c, x, y, sc=1., t=0., build=1., bird=0., aperture=.3, look=(0, 0), step=0., bellows=1.):
    """box camera facing us; build 0..1 drops in legs, box, lens, hood"""
    k = lambda a, b: back(a, b, build)
    with at(c, x, y, sc):
        f = k(0, .3)
        if build > 0:
            for s in (-1, 0, 1):
                up = max(0, sin(step + s * 2)) * 30; fx = s * 150 * f; c.drawLine(s * 30, -330, fx, -20 - up, P(1, 20)); c.drawLine(s * 30, -330, fx, -20 - up, P(0, 3))
                if bird > 0: foot(c, fx, -24 - up, 56 * bird, s)
        if build > .25: h = (1 - k(.25, .5)) * -700; c.drawRoundRect(skia.Rect.MakeXYWH(-165, -620 + h, 330, 300), 10, 10, P(1)); [c.drawRoundRect(skia.Rect.MakeXYWH(-165 + i, -620 + h + i, 330 - 2*i, 300 - 2*i), 8, 8, P(0, 4)) for i in (16, 26)]
        if build > .5: r = 104 * k(.5, .72); c.drawCircle(0, -470, r * 1.12, P(0)); c.drawCircle(0, -470, r, P(1)); c.drawCircle(0, -470, r * .84, P(0, 5)); eye(c, 0, -470, max(1, r * .62), look, 0, aperture)
        if build > .75: h = (1 - k(.75, 1)) * -500; c.drawPath(smooth([(-190, -590 + h), (-170, -668 + h), (0, -700 + h), (170, -668 + h), (190, -590 + h)]), P(1)); c.drawPath(smooth([(-190, -600+h), (-222, -480+h), (-206, -400+h)]), P(1, 26)); c.drawPath(smooth([(190, -600+h), (222, -480+h), (206, -400+h)]), P(1, 26))
def bowl_text(c, cx, cy, r0, r1, s, k=1., size=30, rot=0., n='casr', p=None, squash=1.):
    """inscription spiralling from the rim r1 in to r0; k = how much has been written"""
    f = font(n, size); a = rot; r = r1; i = 0; pitch = size * 1.12; tot = pi * (r1 * r1 - r0 * r0) / pitch; done = 0; p = p or P(1)
    while done < tot * k and r > r0:
        ch = s[i % len(s)]; w = f.measureText(ch) + size * .03; m = w / r / 2; a += m
        if ch != ' ':
            with at(c, cx + cos(a) * r, cy + sin(a) * r, 1, math.degrees(a) + 90): c.drawString(ch, -w / 2, size * .3, f, p)
        a += m; r -= pitch * (2 * m) / tau; done += w; i += 1
    return cx + cos(a) * r, cy + sin(a) * r
