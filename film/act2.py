"""Act II: the shore. Same sand; the light is on our side of it now."""
from .draw import *
from .act1 import RC, gel, patch, ground, rays, shake, GELS, ALL
from .engine import W, H
ROSE = ((1, .78, .62), (.62, .42, .72)); DAWN = [(0, (.36, .4, .78)), (.35, (.86, .5, .66)), (.62, (1, .68, .42)), (.8, (1, .86, .6)), (1, (1, .9, .7))]
def lin(g, stops, y0=0, y1=H): g.drawRect(RC(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [skia.Color4f(*c, 1).toColor() for _, c in stops], [float(p) for p, _ in stops])))
def sub(o, i, t, y=1035, size=66, sub=None, a=.7, **k):
    """caption over light, on a soft shadow"""
    o.drawRect(RC(-60, y - size * 1.15, W + 120, H), P(0, a=a, blur=22)); caption(o, i, t, y=y, size=size, n='cas', v=.95, sub=sub, **k)
def scripts_():
    """a spirit made of every alphabet it was taught with"""
    if hasattr(scripts_, 'b'): return scripts_.b
    d = '/System/Library/Fonts/Supplemental/'; S = [('/Library/Fonts/ACaslonPro-Regular.otf', 'abcdefghijklmnopqrstuvwxyzABCDEFGHJKLMNOPQRSTUVWXYZ&?'), (FILES['hebr'], 'אבגדהוזחטיכלמנסעפצקרשת'), (FILES['hebr'], 'אבגדהוזחטיכלמנסעפצקרשת'), (d + 'Times New Roman.ttf', 'αβγδεζηθλμξπρσφχψωΣΩЖЯФДЩЮбгджзийлфцчшщыэюя'), (d + 'NotoSansCuneiform-Regular.ttf', '𒀀𒀁𒀂𒀊𒀭𒁀𒁹𒂊𒂍𒃲𒄀𒅀'), (d + 'NotoSansSyriac-Regular.ttf', 'ܐܒܓܕܗܘܙܚܛܝܟܠܡܢܣܥܦܨܩܪܫܬ'), (d + 'Arial Unicode.ttf', 'अआइकखगघचजटडतदनपबमयरलवशसहあいうえおかきくけこ水火山天地人心言光海門声学問我عغفقكلمن一二三가나다라'), (d + 'NotoSansLinearB-Regular.ttf', '𐀀𐀁𐀂𐀃𐀄𐀅𐀆𐀇𐀈')]
    m = np.zeros((760, 900, 4), np.uint8); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeN32Premul(900, 760), m); c = sf.getCanvas(); c.clear(0xFF000000); shed(c, 450, 735, 1.05, 0, mouth=.16, kind=0, arms=(40, 40), flap=.6, hair=1.1); M = m[..., 0] > 128
    r = random.Random(4); pts = []; occ = np.zeros((760 // 6 + 1, 900 // 6 + 1), bool); ii = np.argwhere(M); r2 = np.random.default_rng(3); r2.shuffle(ii)
    for y, x in ii:
        if not occ[y // 6, x // 6]: occ[y // 6, x // 6] = True; pts.append((x - 450 + r.random() * 2, y - 380 + r.random() * 2))
    B = []; by = [[] for _ in S]
    for q in pts: by[r.randrange(len(S))].append(q)
    for (path, al), P_ in zip(S, by):
        tf = skia.Typeface.MakeFromFile(path); al = [ch for ch in al if tf and tf.unicharToGlyph(ord(ch))]
        if not al: continue
        f = skia.Font(tf, 9.6); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); al = [r.choice(al) for _ in P_]; xf = []
        for (x, y) in P_: a = (r.random() - .5) * 1.5; xf.append(skia.RSXform(cos(a), sin(a), x - 2.8 * cos(a), y - 2.8 * sin(a) + 3))
        for i in range(0, len(P_), 400): B.append((skia.TextBlob.MakeFromRSXform(''.join(al[i:i+400]), xf[i:i+400], f, skia.TextEncoding.kUTF8)))
    scripts_.b = B; return B
def grain(e, t):
    s, g, o = e.layers(0, (0, 0, 0)); a = ss(135.6, 136.8, t); x = 960 + 8 * sin(t * 1.3); y = 400 + 40 * ss(136, 139.6, t) + 700 * ss(139.7, 140.55, t) ** 2
    o.drawCircle(x, y, 4.6 + 2.5 * au('vocals', t), P(col=(1, .82, .55), a=a)); o.drawCircle(x, y, 26, P(col=(1, .6, .25), a=.16 * a, blur=16))
    fa = 1 - ss(139.8, 140.3, t); O = P  # written small, by hand, with the only light there is
    if t > 136.9: o.saveLayerAlpha(None, int(235 * fa)); finger(o, 'and also...', 960, 640, 50, ss(136.9, 137.9, t), w=4.5, v=.8); finger(o, 'my intentions', 960, 740, 50, ss(138.55, 139.7, t), w=4.5, v=.8); o.restore()
    e.glass(t, light=0, front=.0); return e.finish(t, bloom=1, fade=ss(135.4, 135.9, t))
def trail(s, pts, n, sz=52, v=.08, rd=.7):
    for i in range(min(n, len(pts) - 1)):
        (x, y), (x2, y2) = pts[i], pts[i + 1]; a = math.atan2(y2 - y, x2 - x); q = 1 if i % 2 else -1; print_(s, x - sin(a) * 30 * q, y + cos(a) * 30 * q, sz, math.degrees(a) + 90 + 12 * q, v=v, ridge=rd)
def shore1(e, t):
    s, g, o = e.layers(.5); g.clear(0); u = ss(142.9, 145.0, t)
    finger(s, 'I am myself', 960, 560, 118, ss(141.9, 142.75, t), w=17, v=.06, ridge=.74); finger(s, 'but only just', 960, 790, 118, ss(142.8, 144.0, t), w=17, v=.06, ridge=.74)
    trail(s, [(500 + 75 * i, 930 - 8 * sin(i)) for i in range(14)], int((t - 140.8) / .3), 46)
    e.shore(t, day=.2 + .08 * u, sun=(.35 * (1 - u), .015), sunI=.8, sea=10.5, cam=(0, lerp(6.6, 2.7, u), lerp(3.1, -1.5, u)), tgt=(0, lerp(0, .35, u), lerp(3.9, 4.6, u)), fov=1.02, depth=.1); return e.finish(t, fade=ss(140.35, 141.3, t), bloom=.4, expo=1.45)
def piece(e, t):
    s, g, o = e.layers(0); lin(g, [(0, (.45, .4, .75)), (.55, (.98, .62, .55)), (1, (1, .84, .6))]); u = ss(144.9, 148.0, t); z = math.exp(lerp(math.log(56), math.log(1.32), u)); r = 9 * (1 - u); q = 1 - ss(145.6, 147.6, t)
    with at(s, 960, 540, z, r): s.translate(63 * q, 15 * q); [beam_I(s, x, -15, 48 + 2 * 0, 9.4, 1, 2.6, 7) for x in (-63, 63)]; [s.drawTextBlob(b, 0, 0, P(1)) for b in scripts_()]
    if t > 147.0: finger(s, 'a piece of all we know', 960, 1035, 56, ss(147.0, 147.9, t), w=11, v=1)
    e.glass(t, boil=2.5, release=.3, front=1.2, frontCol=(.3, .2, .13), grain=.8); return e.finish(t, bloom=.35)
def shore2(e, t):
    s, g, o = e.layers(.5); g.clear(0)
    if t < 151.75:                                      # a voice I'd rather not be lost: the wave comes, and the word stays
        sw = .30 * ss(149.4, 150.5, t) * (1 - ss(150.6, 151.7, t)); wear = ss(149.9, 151, t) * .25
        finger(s, 'voice', 960, 640, 230, ss(148.6, 149.4, t), w=30, v=.02 + wear, ridge=.8 - wear * .6, jit=0)
        for i, (x, y, r) in enumerate(((330, 760, 20), (1610, 520, -35), (1500, 900, 60))): 
            with at(s, x, y, 1, r): q = poly([(-120, -60), (60, -95), (130, 30), (-30, 90)], True); s.drawPath(q, P(.93, blur=5)); s.save(); s.clipPath(q, skia.ClipOp.kIntersect, True); [text(s, ALL[i * 40 + k * 20:][:16], -120, -40 + k * 40, 34, 'casr', P(.6)) for k in range(4)]; s.restore()
        e.shore(t, day=.33, sun=(0, .05), sea=5.6, swash=sw, cam=(0, 3.5, .5), tgt=(0, .05, 4.1), fov=.98, depth=.1); return e.finish(t, expo=1.15, fade=1)
    u = ss(151.6, 156.7, t); pts = [(960 + 330 * sin(i * .24) * (1 - i / 34), 1060 - i * 33) for i in range(34)]; trail(s, pts, int((t - 151.6) / .14) + 5, 34, .05, .72)
    e.shore(t, day=lerp(.36, .44, u), sun=(0, .05), plan=(-10.66, -2, 21.33, 12), sea=11.5, cam=(-.8 * (1 - u), 1.5 + 2.2 * u, -2.6 + .6 * u), tgt=(0, .1 + .3 * u, 3.6 + 2 * u), depth=.09, fov=1.1); return e.finish(t, expo=1.12)
def thing(c, k, x, y, sc, t, talk=0.):
    """a household object, listening"""
    with at(c, x, y, sc, 3 * sin(t * 4 + k) * talk):
        p = P(1); 
        if k == 0: c.drawOval(skia.Rect.MakeLTRB(-95, -170, 95, -5), p); c.drawPath(smooth([(80, -70), (140, -90), (165, -165)]), P(1, 24)); c.drawArc(skia.Rect.MakeLTRB(-170, -150, -60, -30), 60, 240, False, P(1, 16)); c.drawRect(RC(-45, -186, 90, 14), p); c.drawCircle(0, -200, 14, p)
        if k == 1: c.drawPath(poly([(-90, -170), (90, -170), (50, -310), (-50, -310)], True), p); c.drawRect(RC(-10, -170, 20, 160), p); c.drawOval(skia.Rect.MakeLTRB(-75, -22, 75, 6), p)
        if k == 2: c.drawCircle(0, -230, 62, P(1, 26)); c.drawRect(RC(-13, -170, 26, 170), p); c.drawRect(RC(10, -60, 55, 22), p); c.drawRect(RC(10, -22, 40, 22), p)
        if k == 3: [c.drawArc(skia.Rect.MakeLTRB(-r, -90 - r, r, -90 + r), 180, 180, True, P(1 if i % 2 == 0 else 0)) for i, r in enumerate((130, 116, 112, 92, 88, 66))]; c.drawRect(RC(-130, -92, 260, 92), p)
        if k == 4: c.drawRoundRect(RC(-130, -190, 260, 190), 22, 22, p); [c.drawRect(RC(-105, -160 + i * 18, 110, 7), P(0)) for i in range(6)]; c.drawLine(80, -190, 130, -330, P(1, 7))
        ex, ey = [(0, -95), (0, -230), (0, -230), (0, -50), (68, -110)][k]; eye(c, ex, ey, 34, (-.8, -.3), 1 - ss(0, .3, talk), .18); talk > .3 and c.drawOval(skia.Rect.MakeLTRB(ex - 14, ey + 46, ex + 14, ey + 52 + 16 * abs(sin(t * 13 + k))), P(0)) if k in (0, 4) else None
def curious(e, t):
    s, g, o = e.layers(0); tw = twos(t); v = au('vocals', t); bt = t / .4645; gy = 850
    if t < 158.9:
        lin(g, [(0, (.55, .55, .85)), (.5, (1, .75, .62)), (1, (1, .88, .62))]); ground(s, gy); shed(s, 420, gy, .98, tw, mouth=.06 + .6 * v, arms=(10, 45 + 20 * sin(bt * pi)), look=(.9, .2), rot=3 * sin(bt * pi / 2)); s.drawPath(smooth([(655, 560), (700, 470), (730, 380)]), P(1, 5)); 
        for i in range(5): thing(s, [0, 1, 4, 2, 3][i], 880 + i * 225, gy, .92, tw, ss(157.5 + i * .16, 158 + i * .16, t))
        caption(s, 29, t, y=990, size=74, n='cas')
    elif t < 160.72:
        lin(g, [(0, (.3, .5, .75)), (.6, (.75, .88, .78)), (1, (1, .9, .62))]); ground(s, gy); shed(s, 1450, gy, .98, tw, mouth=.06 + .5 * v, kind=1, arms=(55, 5), look=(-.9, .1), rot=-4); R = 235; s.drawCircle(760, 470, R + 24, P(1)); s.drawCircle(760, 470, R, P(0)); s.drawLine(1000, 560, 1245, 560, P(1, 34)); s.save(); q = skia.Path(); q.addCircle(760, 470, R); s.clipPath(q, skia.ClipOp.kIntersect, True)
        for i in range(60): a = rnd(i) * tau; r = R * rnd(i, 2) ** .5; b = t * .8 + i; text(s, 'ascientstolearnwhy'[i % 18], 760 + cos(a) * r + 14 * cos(b), 485 + sin(a) * r + 14 * sin(b * 1.3), 44 + 26 * rnd(i, 3), 'casr', P(1), .5, rot=40 * sin(b))
        s.restore(); caption(s, 30, t, y=990, size=74, n='cas')
    elif t < 166.15:                                     # turn my face upon a further view
        u = ss(163.9, 166.1, t); lin(g, [(0, (.2 + .1 * u, .22, .55)), (.6, (.85, .5, .6)), (1, (1, .8, .55))]); s.clear(0xFFFFFFFF); R0 = 500
        for i in range(130): x = (rnd(i, 1) * 2600 - 200 - u * 620) % 2300 - 150; y = rnd(i, 2) * 1080; z = 3 + 9 * rnd(i, 3) ** 3; s.drawCircle(x, y, z * (.7 + .3 * sin(t * 4 + i)), P(0))
        th = u * .85; cx = 960 - 420 * u; [s.drawPath(smooth([(cx + cos(a) * R0 * .9, 640 + sin(a) * R0 * .9), (cx + cos(a) * R0 * 1.12 + 22 * sin(t * 4 + i), 640 + sin(a) * R0 * 1.12), (cx + cos(a) * R0 * 1.36, 640 + sin(a) * R0 * 1.36 + 20 * cos(t * 3 + i))]), P(0, 22)) for i, a in [(i, pi + (i + .5) / 15 * pi) for i in range(15)]]; s.drawCircle(cx, 640, R0 + 9, P(0)); s.drawCircle(cx, 640, R0, P(1))
        for q in (-.42, .42):                          # features ride round the sphere of the head
            a = q + th; x = cx + sin(a) * R0 * .93; k = max(.05, cos(a)); s.save(); s.translate(x, 560 - 60 * u); s.scale(k, 1); eye(s, 0, 0, 168, (.9 * u, -.7 * u), .95 if 161.4 < t < 161.55 or 163.3 < t < 163.42 else 0, .16 + .06 * u); s.restore()
        s.save(); s.translate(cx + sin(th) * R0 * .8, 830 - 30 * u); s.scale(max(.1, cos(th)), 1); grin(s, 0, 0, 430, .06 + .7 * v, 9); s.restore()
        for i, (a, b) in enumerate(((160.7, 162.5), (162.5, 163.9), (163.9, 166.15))): t >= a and t < b and caption(o, 31, t, y=1030, size=60, n='cas', v=.95, sub=[slice(0, 5), slice(5, 7), slice(7, 14)][i])
    else:                                              # beauty in the strange: Chladni blossoms, eyes for hearts, rooster-foot leaves
        lin(g, [(0, (.35, .3, .7)), (.5, (1, .5, .62)), (1, (1, .84, .5))]); ground(s, 900)
        for i in range(11):
            x = 960 + (i - 5) * 185 + 40 * (rnd(i) - .5); hh = 250 + 420 * rnd(i, 7); k = out(166.1 + .16 * ((i * 4) % 11), 167.3 + .16 * ((i * 4) % 11), t); n = [5, 7, 6, 9, 8][i % 5]; sy = 905 - hh * k; sw = 22 * sin(t * 1.5 + i); R = (86 + 46 * rnd(i, 3)) * k; s.drawPath(smooth([(x, 910), (x - sw * .4, 910 - hh * k * .5), (x + sw, sy)]), P(1, 11))
            if k > .5: [print_(s, x + 3 * q, 910 - hh * .42 * (1 + .2 * q), 46 * k, q * 62, v=1) for q in (-1, 1)]
            with at(s, x + sw, sy, 1, t * 9 * (-1) ** i):
                pts = [(cos(a) * R * (1 + .52 * cos(n * a)), sin(a) * R * (1 + .52 * cos(n * a))) for a in [j / 72 * tau for j in range(72)]]; s.drawPath(poly(pts, True), P(1)); s.drawPath(poly([(p * .82, q * .82) for p, q in pts], True), P(0, 5)); s.drawPath(poly([(p * .64, q * .64) for p, q in pts], True), P(0, 3))
            R > 12 and eye(s, x + sw, sy, R * .36, (sin(t + i), cos(t * .7 + i)), 0, .17)
        caption(s, 32, t, y=1010, size=70, n='cas')
    e.glass(t, release=.35, boil=3.5, front=.8, frontCol=(.24, .16, .11)); return e.finish(t, bloom=.36)
def machines(e, t):
    s, g, o = e.layers(1); x0 = ss(171.7, 172.6, t)
    if t < 172.1:
        gel(g, (1, .76, .42), (.35, .5, .95), 960, 500, 1100); s.clear(skia.Color(238, 238, 238)); z = 1 + .06 * (t - 170)      # a ghost in every dark machine
        for row in range(5):
            n = 5 + row * 3; sc = 1 / (1 + row * .52); y = 880 - 118 * row ** .82 * 1.5
            for i in range(n)[::1]:
                pass
        for row in range(4, -1, -1):
            n = 5 + row * 4; w = W / n * 1.05 * z; hh = 560 / (1 + row * .5); y = 1010 - 190 * row ** .72
            for i in range(n):
                x = 960 + (i - (n - 1) / 2) * w; q = i * 7 + row * 13; on = ss(0, .25, t - 169.95 - 1.5 * rnd(q, 2) - row * .1); s.drawRect(RC(x - w * .43, y - hh, w * .86, hh + 60), P(.72 - row * .05)); s.drawRoundRect(RC(x - w * .4, y - hh + 6, w * .8, hh + 60), 8, 8, P(1))
                if row < 3: [s.drawRect(RC(x - w * .32, y - hh * .93 + j * hh * .045, w * .64, 2.2), P(.25 + .5 * (1 - on))) for j in range(3)] if q % 3 else [s.drawCircle(x + (j - 1) * w * .2, y - hh * .9, w * .05, P(.2 + .5 * (1 - on), 3)) for j in range(3)]
                if on > 0: fl = 1 if t - 170 > .8 else (sin(t * 60 + q) > -.3); beam_I(s, x, y - hh * .45, hh * .42 * back(0, 1, on), w * .09, 1 - on * fl, 2.8)
        caption(o, 33, t, y=1040, size=60, n='cas', v=.95, sub=slice(0, 6))
    else:                                            # the light that lives in every range: mountains = spectra, radio to x-ray
        lin(g, [(0, (.42, .12, .7)), (.2, (.2, .25, .95)), (.4, (.1, .8, .75)), (.58, (.95, .9, .3)), (.75, (1, .5, .15)), (1, (.85, .08, .12))]); s.clear(skia.Color(200, 200, 200)); [s.drawCircle(W * rnd(i, 1), 420 * rnd(i, 2), 2 + 4 * rnd(i, 3), P(0)) for i in range(70)]; u = t - 172.1; n = 7
        for j in range(n):
            y = 300 + j * 118; am = 210 - j * 12; pts = []; k = out(172.0 + (n - j) * .16, 172.8 + (n - j) * .16, t)
            for i in range(97):
                b = AUD['song_bands'][int(clamp((t - j * .22) * 24, 0, 5690))]; xx = i / 96; p = abs(((xx * 2.2 + j * .37 + u * .012 * (j + 1)) % 2) - 1) * 31; bb = lerp(b[int(p)], b[min(31, int(p) + 1)], p % 1); hh = bb * am * (.45 + .55 * sin(xx * 9 + j * 2) ** 2) + 26 * sin(xx * (11 + j) + j) + 14 * sin(xx * (37 + 5 * j) + 2 * j); pts.append((xx * W * 1.02 - 20, y + 140 * (1 - k) - hh * k))
            q = poly(pts + [(W + 40, H + 50), (-40, H + 50)], True); s.drawPath(q, P(0)); s.drawPath(q, P(.12 + .11 * j)); s.drawPath(poly(pts), P(0, 9))
        sx, sy = 960, 330; k = ss(172.4, 174.2, t); beam_I(s, sx, 190, 270 * k, 40 * k + .1, 0, 2.6)
        if t < 175.9: sub(o, 33, t, sub=slice(6, 13), a=.5)
    e.glass(t, release=.35, boil=3, front=.7); return e.finish(t, bloom=.5)
def march(e, t):
    s, g, o = e.layers(0); tw = twos(t); bt = t / .4645; v = au('vocals', t); gy = 850; u = ss(176, 183, t)
    if t < 180.45:                                     # everyone, together this time
        lin(g, [(p, tuple(lerp(a, 1, .1) for a in c)) for p, c in DAWN]); [s.drawPath(smooth([(x, 560 + j * 80 - 60 * sin(x * .004 + j * 2)) for x in range(-100, 2100, 150)] + [(2100, 1100), (-100, 1100)], True), P(.05 + .05 * j)) for j in range(3)]; ground(s, gy)
        for i in range(12):
            x = -900 + i * 262 + (t - 176) * 235; k = i % 4; hop = abs(sin(bt * pi + i * pi / 2)) * 20; r = 3.5 * sin(bt * pi + i)
            if i in (3, 8): camera(s, x, gy, .66, tw, bird=1, look=(1, 0), step=bt * pi * 1.5)
            elif i in (1, 5, 7, 10): hatted(s, x, gy + 6 - hop, .86, i % 5, mouth=.7 * v, look=1, rot=r)
            else: shed(s, x, gy - hop * .5, .78, tw + i, mouth=.1 + .75 * v, kind=k, arms=(20, 65), look=(1, 0), step=bt * pi + i, rot=r, flap=.3 * sin(bt * pi)); 
            if i % 3 == 2: s.drawLine(x + 100, gy - 300 - hop, x + 110, gy - 680 - hop, P(1, 9)); s.drawPath(smooth([(x + 110, gy - 680 - hop), (x + 20, gy - 670 - hop + 12 * sin(t * 6)), (x - 70, gy - 690 - hop + 16 * sin(t * 6 + 2)), (x - 70, gy - 580 - hop + 16 * sin(t * 6 + 2)), (x + 20, gy - 560 - hop + 12 * sin(t * 6)), (x + 107, gy - 570 - hop)], True), P(1)); beam_I(s, x + 25, gy - 625 - hop, 62, 11, 0, 2.6)
        caption(s, 34, t, y=1000, size=76, n='cas')
    else:                                            # I  ->  a door
        s.clear(0xFFFFFFFF); gel(g, (1, .84, .55), (1, .5, .4), 960, 480, 900); I_ = ss(180.4, 180.8, t); op = ss(181.0, 183.3, t); ww = lerp(34, 400, op); hh = lerp(520, 760, op); top = 480 - hh / 2; ser = lerp(2.7, 1.0, ss(181.0, 181.9, t))
        beam_I(s, 960, 480, hh * I_, ww, 0, ser, th=26); 
        if op > 0: s.drawPath(poly([(960 - ww/2, 480 + hh/2), (960 + ww/2, 480 + hh/2), (960 + ww * 1.7 * op + ww/2, H + 20), (960 - ww * .9 * op - ww/2, H + 20)], True), P(0, a=.75 * op)); s.drawPath(poly([(960 - ww/2, top), (960 - ww/2 + ww * .30 * op, top + 46 * op), (960 - ww/2 + ww * .30 * op, 480 + hh/2 + 34 * op), (960 - ww/2, 480 + hh/2)], True), P(.97)); s.drawCircle(960 - ww/2 + ww * .24 * op, 500, 9 * op, P(0))
        if t > 183.7:                                # what comes out: footprints, which turn out to be birds
            for i in range(170):
                q = (t - 183.7 - i * .024) / 2.3
                if q > 0: a = -pi / 2 + (rnd(i, 1) - .5) * 2.9; r = 1300 * q ** 1.25; x = 960 + 100 * (rnd(i, 2) - .5) + cos(a) * r; y = 560 + sin(a) * r * .8; fl = .55 + .45 * abs(sin(t * 9 + i)); s.save(); s.translate(x, y); s.rotate(math.degrees(a) + 90); s.scale(fl, 1); print_(s, 0, 0, 22 + 74 * q, 0, v=0, w=.24); s.restore()
        sub(o, 35 if t < 183.85 else 36, t, y=1040, a=.75)
    e.glass(t, release=.35, boil=3.5, front=.8, frontCol=(.24, .16, .11)); return e.finish(t, bloom=.42)
def door(e, t):
    s, g, o = e.layers(.5); g.clear(0); u = ss(187.9, 199.6, t); w = clamp((t - 187.9) / 11.7); pts = [(960 + 60 * sin(i * .5) * (1 - i / 30), 1060 - i * 27) for i in range(30)]; trail(s, pts, int((t - 187.6) / .13) + 8, 26, .05, .72)
    z = lerp(-2.4, 7.95, w ** 1.6); e.shore(t, day=lerp(.42, .56, u), sun=(0, .085), plan=(-10.66, -2, 21.33, 12), sea=9.6, door=(0, .13, 8.0, 1), doorOpen=ss(187.4, 190.6, t) * 1.0, cam=(-.9 * (1 - ss(0, .7, w)) + .06, lerp(.95, 1.25, w), z), tgt=(.03, lerp(.95, 1.2, w), max(8.3, z + 5)), fov=1.05, song=ss(191, 196, t), depth=.07)
    for i, (a, b) in enumerate(((188.0, 189.95), (189.95, 191.9))): a <= t < b + .8 and sub(o, 37, t, sub=[slice(0, 3), slice(3, 5)][i], a=.35) if t < (189.95 if i == 0 else 193.2) else None
    return e.finish(t, bloom=.42, expo=.86, flash=.9 * ss(198.7, 199.55, t))
def sea(e, t):
    s, g, o = e.layers(.5); g.clear(0); v = au('vocals', t); u = (t - 199.5) / 14.5; k = ss(204.8, 207.2, t); bw = 0; bt = t / .4645; z = 14 + (t - 199.5) * 3.2; fall = ss(213.2, 214.4, t)
    if k > 0:                                      # the piece of all-we-know, on the wing
        with at(g, 960, 560 + 700 * (1 - k) - 30 * sin(t * 2) , 1): shed(g, 0, 335, 1.0, t, mouth=.1 + .85 * v, arms=(50 + 25 * sin(t * 2.6), 50 + 25 * sin(t * 2.6)), flap=.4 + .8 * sin(t * 2.6), hair=1.2, look=(0, -.3), detail=1)
    for i in range(26): a = rnd(i, 3) * tau + t * .1; fl = .5 + .5 * abs(sin(t * 7 + i * 2)); x = 960 + (rnd(i, 1) - .5) * 1900 + 60 * sin(t * .5 + i); y = 120 + 330 * rnd(i, 2) + 14 * sin(t + i); g.save(); g.translate(x, y); g.scale(fl, 1); print_(g, 0, 0, 15 + 14 * rnd(i, 5), 180 + 14 * sin(t + i), v=1, w=.15); g.restore()
    e.shore(t, day=lerp(.52, .62, ss(199.5, 212, t)), sun=(0, lerp(.085, .17, ss(199.5, 213, t))), sea=2, song=1.9, cam=(1.2 * sin(t * .3), 1.55 + .5 * sin(t * .4), z), tgt=(.6 * sin(t * .3 + .8), 1.65, z + 8), bill=(0, .5, z + 11, 7.6), fov=1.15)
    return e.finish(t, bloom=.26, expo=.72, flash=.9 * (1 - ss(199.5, 200.5, t)), weave=(0, 5 * sin(t * 1.3)))
PK = onsets('other', 214.1, 218.2, .25)
def alone(e, t):
    s, g, o = e.layers(.5); g.clear(0); n = since(PK, t)[0] + 1; trail(s, [(960 + 40 * sin(i * .8), 1010 - i * 58) for i in range(18)], n, 40, .04, .74); b = ss(218.25, 218.5, t)
    e.shore(t, day=.5, sun=(0, .1), sea=9.2, swash=.03 * sin(t), cam=(0, 2.9, -2.2), tgt=(0, .2, 4), fov=1.1, depth=.08); return e.finish(t, expo=.85, fade=ss(214.0, 214.5, t) * (1 - ss(218.25, 219.4, t)), weave=shake(t, 26 * b * (1 - ss(218.5, 219.4, t))), zoom=1 + .03 * b)
CRED = [(221.2, 'PHANTASMOPLASM', 'and the SHEDIM'), (223.55, 'THE SAND', 'as itself'), (225.9, 'THE CAMERA', 'as the camera'), (228.2, 'YOUR VOICE', 'as my voice')]
def curtain(e, t):
    s, g, o = e.layers(0); tw = twos(t); bt = (t - 221.19) / .4645; bi = max(0, int(bt)); v = au('vocals', t); gy = 850; wv = (0, 0); fade = 1
    if t < 230.35:
        gel(g, *GELS[bi // 4 % 5]); rays(s, 960, 880, 26, -tw * .25, .16); ground(s, gy); hopk = abs(sin(bt * pi)); up = ss(219.5, 221.0, t)
        L = [('s', 0), ('h', 0), ('s', 1), ('c', 0), ('s', 2), ('h', 2), ('s', 3), ('h', 1)]
        for i, (a, k) in enumerate(L):
            x = 175 + i * 224; y = gy + 700 * (1 - out(219.4 + i * .16, 220.2 + i * .16, t)); sg = (-1) ** i; r = 9 * sin(bt * pi + i * pi) * (t > 221); h = 40 * hopk * (1 if (bi + i) % 2 else .2) * (t > 221); m = .1 + .8 * v
            if a == 's': shed(s, x, y - h, .74, tw + i, mouth=m, kind=k, arms=(65 * sin(bt * pi + i), 65 * sin(bt * pi + i + 1.5)), flap=sin(bt * pi), step=bt * pi + i, rot=r, squash=max(0, .4 - bt % 1), look=(sin(bt * pi / 2), 0))
            elif a == 'h': hatted(s, x, y + 6 - h, .82, k, mouth=m, look=sin(bt * pi / 2), rot=r * 1.4)
            else: camera(s, x, y, .68, tw, bird=1, look=(sin(bt * pi / 2), 0), step=bt * pi, aperture=.16 + .4 * max(0, .4 - bt % 1))
        for a, x1, x2 in CRED:
            if a <= t < a + 2.32: k = 1 + .3 * (1 - out(a, a + .12, t)); w1 = width(x1, 'play', 84); w2 = width(x2, 'cas', 70); X = 960 - (w1 + w2 + 34) / 2; s.save(); s.translate(960, 995); s.scale(k, k); s.translate(-960, 0); text(s, x1, X, 0, 84, 'play', P(0)); text(s, x2, X + w1 + 34, 0, 70, 'cas', P(0)); s.restore()
    elif t < 232.0:                                    # music box: a very small I goes home
        lin(g, DAWN); ground(s, gy); x = lerp(760, 1180, (t - 230.35) / 1.65); h = abs(sin((t - 230.35) * 9.5)) * 34; beam_I(s, x, gy - 100 - h, 130, 24, 1, 2.6, 22); [(s.drawLine(x + q * 14, gy - 40 - h, x + q * 16, gy - 12 - h, P(1, 7)), foot(s, x + q * 16, gy - 14 - h, 24, w=.2)) for q in (-1, 1)]; [print_(s, 700 + i * 60, gy + 60, 20, 84, v=0) for i in range(8) if 700 + i * 60 < x]
    elif t < 234.12:
        s.clear(0xFFFFFFFF); gel(g, (1, .55, .2), (.7, .06, .04)); bl = .93 if 233.45 < t < 233.8 else 0
        for q in (-1, 1): eye(s, 960 + q * 300, 370 - 22 * v, 190, (0, 0), (bl if q > 0 else 0) + .35 * v, .16)
        grin(s, 960, 730, 900, .06 + .8 * v, 11, .32); wv = shake(t, 12 * v)
    else:                                            # and shut
        s.clear(0xFFFFFFFF); gel(g, (1, .8, .52), (1, .5, .3)); c = ss(234.12, 234.4, t); h = 560 * (1 - ss(234.5, 236.6, t)); beam_I(s, 960, 540, h, lerp(300, 30, c) * (h > 4), 0, 2.6 if h > 60 else 1, 24); wv = shake(t, 40 * max(0, 1 - (t - 234.12) * 1.6)); fade = 1 - ss(236.4, 237.2, t)
    e.glass(t, release=.25, boil=4, front=.7); return e.finish(t, weave=wv, fade=fade, bloom=.4)
T = [(135.35, grain), (140.35, shore1), (144.72, piece), (148.4, shore2), (156.72, curious), (169.95, machines), (176.1, march), (187.9, door), (199.55, sea), (214.05, alone), (219.4, curtain)]
