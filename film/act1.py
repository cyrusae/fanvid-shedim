"""Act I: the lantern. Light comes from behind; everything is a silhouette with an opinion."""
from .draw import *
from . import draw as D
from .engine import W, H
RC = skia.Rect.MakeXYWH; AMB = (1, .68, .3)
def gel(g, a, b=None, x=960, y=500, r=1150):
    """hand-tinted light: colour a in the middle, b at the edges"""
    b = b or tuple(q * .45 for q in a); p = skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [skia.Color4f(*a, 1).toColor(), skia.Color4f(*b, 1).toColor()])); g.drawRect(RC(0, 0, W, H), p)
def patch(g, x, y, r, col, a=1.): g.drawCircle(x, y, r, P(col=col, a=a, blur=r * .35))
def ground(c, y=880, v=1., t=0): c.drawPath(smooth([(-40, H + 60), (-40, y + 6), (300, y - 5), (700, y + 5), (1200, y - 4), (1600, y + 5), (1960, y), (1960, H + 60)]), P(v))
def rays(c, x, y, n, rot, v=.35, r=1700, w=.5):
    for i in range(n):
        a = rot + i / n * tau; b = a + tau / n * w; c.drawPath(poly([(x, y), (x + cos(a)*r, y + sin(a)*r), (x + cos(b)*r, y + sin(b)*r)], True), P(v))
def kick(t, k='drums_on', amt=1.): return au(k, t) * amt
def shake(t, a): return (a * (rnd(twos(t, 24), 1) - .5), a * (rnd(twos(t, 24), 2) - .5))
BOWL = 'I am myself but am I really? I am myself with something changed. I am myself but from outside me. My sounds and colors disarranged. '
PL = onsets('other', 5.6, 10.3, .3)
def intro(e, t):
    s, g, o = e.layers(1); w = ws(0); boil = 5
    if t < 5.9 or 10.2 <= t < 10.75:
        gel(g, (1, .78, .5)); k = out(1.9, 2.35, t) if t < 6 else 1; h = 520; wob = 6 * ss(4.7, 5.8, t) * sin(t * 31)
        if k > 0:
            s.save(); s.clipRect(RC(0, 0, W, 420 - h/2 + h * k + (30 if k >= 1 else 0))); beam_I(s, 960 + wob, 420, h, 38, 0, lerp(1, 2.7, out(2.5, 2.75, t)) if t < 6 else 2.7, th=26); s.restore()
        a = out(2.95, 3.5, t) if t < 6 else 0   # "myself": a reflection
        if a: beam_I(s, 960 - wob, 420 + h * 1.0 + 60, h * a, 38, 1 - .32 * a, 2.7, th=26)
        if t < 6: finger(s, 'but am I really?', 960, 905, 62, ss(4.05, 5.9, t), w=8)
    else:
        i, d = since(PL, t); q = max(i, 0); n = [2, 3, 5, 8, 13, 21, 34][q % 7] if t < 9.8 else 2   # the signal breaks: one I becomes many
        cols = [(1, .25, .1), (.2, .9, .7), (1, .75, .2), (.35, .45, 1), (1, .3, .6)]; gel(g, cols[q % 5], cols[(q + 2) % 5], x=300 + 1300 * rnd(q, 5))
        for j in range(n):
            x = W * (j + .5) / n + 40 * (rnd(q, j) - .5); hh = 300 + 700 * rnd(q, j, 3) * (1 - min(d, .5)); beam_I(s, x, 540 + 160 * (rnd(j, q, 8) - .5), hh, max(5, 760 / n * .28), 0, 2.2, th=max(5, 300 / n * .3))
        boil = 9 + 30 * max(0, 1 - d * 6)
    if t >= 10.75:                                            # the I is a pupil
        gel(g, (1, .72, .38), (.8, .2, .08)); s.clear(0xFFFFFFFF); op = out(10.75, 11.5, t); bl = 1 - op
        lk = (0, 0) if t < 12.4 else (-1, 0) if t < 12.95 else (1, 0) if t < 13.6 else (0, .2)
        if 14.05 < t < 14.25: bl = .95
        eye(s, 960, 540, 330 + 6 * au('vocals', t), lk, bl, .16)
        for i in range(24): a = i / 24 * tau; r0, r1 = 440, 440 + (50 + 200 * au('vocals', t - i * .01)) * op; s.drawPath(poly([(960 + cos(a)*r0, 540 + sin(a)*r0), (960 + cos(a)*r1, 540 + sin(a)*r1)]), P(0, 7))
    e.glass(t, boil=boil, release=.6); return e.finish(t, bloom=.4, ca=.012 if 5.9 < t < 10.2 else 0, expo=1.1)
def outside(e, t):
    s, g, o = e.layers(1); dis = ss(23.3, 27.2, t); z = lerp(5.9, 2.0, ss(14.4, 17.2, t)); z = lerp(z, .92, ss(20.2, 22.3, t))
    gel(g, (1, .7, .36), (.75, .2, .1))
    if dis > 0:                                             # colours come loose from their places
        for i, c in enumerate([(1, .15, .1), (.1, .75, .6), (1, .8, .1), (.25, .3, 1), (.9, .2, .8), (.3, 1, .3)]): a = i * 1.05 + t * .5; patch(g, 960 + cos(a) * 560 * dis, 540 + sin(a) * 330 * dis, 430, c, .85 * dis)
    fx = lerp(-60, 0, ss(15.8, 17.2, t)) * z; ey = 540 - 0
    with at(s, 960 - fx, ey + (640 * .0) + 352 * z, z, 0):
        two = ss(16.2, 16.6, t); shed(s, 0, 0, 1, twos(t), mouth=.04 + .7 * au('vocals', t) * ss(18.6, 19, t), look=(sin(t * 1.3) * .5, 0), arms=(-30, -30), hair=1)
        if two < 1: s.drawCircle(60, -110 - 330 + 88, 70, P(1, a=1)); eye(s, 60, -352, 56, (0, 0), 1 - two) if two > .05 else None
    k = ss(19.9, 24.5, t)
    if k > 0:
        sz = 40; f = font('casr', sz); a = -pi / 2 + t * .05; r = 505.; i = 0; pit = sz * 1.15; n = int(480 * k)
        while i < n and r > 330:
            ch = BOWL[i % len(BOWL)]; w = f.measureText(ch) + 2; a += w / r; dr = dis * dis; q = rnd(i, 4); 
            x = 960 + cos(a) * r + dr * 900 * (rnd(i, 1) - .5); y = 540 + sin(a) * r + dr * 600 * (rnd(i, 2) - .5)
            with at(s, x, y, 1 + dr * q, math.degrees(a) + 90 + dr * 400 * (q - .5)): s.drawString(ch, -w / 2, 12, f, P(0))
            r -= pit * w / r / tau; i += 1
    bang = t > 27.32
    if bang: s.clear(0xFF000000)
    if 15.7 < t < 19.6: s.drawRect(RC(0, 925, W, 160), P(1)); finger(s, 'with something changed', 960, 1010, 58, ss(15.8, 17.9, t), w=8)
    e.glass(t, wind=(26, 5) if bang else (0, 0), release=.03 if bang else .5, erode=.05 if bang else 0, boil=5 + 10 * dis)
    return e.finish(t, weave=shake(t, 26 * max(0, 1 - (t - 27.32) * 1.2)) if bang else (0, 0), ca=.02 * dis, expo=1.05)
MAR = onsets('other', 29.2, 36.4, .3)
def ashes(e, t):
    s, g, o = e.layers(.34); gel(g, (1, .9, .68), (.8, .45, .2)); ttl = t > 33.0
    if not ttl:
        for i, x in enumerate(MAR):
            if x <= t: u = i / 15; print_(s, 130 + u * 1800, 800 - 270 * sin(u * 2.6) + (46 if i % 2 else -46), 74, 74 - 60 * u + (14 if i % 2 else -14), v=0, ridge=.75)
        L = ['Take sifted ashes and scatter them around your bed.', 'In the morning you will see', 'something like the footprints of a rooster.']
        for i, q in enumerate(L):
            a = ss(29.3 + i * .8, 29.8 + i * .8, t); text(s, q, 110, 130 + i * 74, 58, 'cas', P(1, a=a))
        text(s, 'Talmud, Berakhot 6a', 110, 130 + 3 * 74 - 8, 34, 'casr', P(1, a=.8 * ss(31.6, 32, t)))
    else:
        s.clear(0xFF000000); rays(s, 960, 560, 22, t * .12, .2); i, d = since(MAR, t); b = 1 + .025 * max(0, 1 - d * 6)
        gel(g, (1, .62, .22), (.85, .12, .06))
        with at(s, 960, 540, b):
            A = 'PHANTASMOPLASM'; n = int(ss(33.0, 34.4, t) * len(A) + .99); f = font('play', 148); wd = f.measureText(A); x = -wd / 2
            for j, ch in enumerate(A):
                if j < n: s.drawString(ch, x, -110 - 46 * sin(j / 13 * pi), f, P(1))
                x += f.measureText(ch)
            if t > 34.5: text(s, 'and the', 0, 10, 84, 'cas', P(1), .5)
            if t > 34.9: fit(s, 'SHEDIM', -220, 250, 900, 'play', P(1), 260)
            if t > 35.3: heb(s, 'שֵׁדִים', 530, 225, 290)
            if t > 35.7: s.drawRect(RC(-820, 318, 1640, 8), P(1)); s.drawRect(RC(-820, 334, 1640, 3), P(1)); text(s, 'A  PHANTASMAGORIA  IN  SAND', 0, 392, 40, 'casr', P(1), .5)
    e.glass(t, release=.35, boil=4); return e.finish(t, weave=(1.5 * sin(t * 9), 0))
GROOVE = onsets('drums', 36.4, 42, .3); STOMP = [44.0, 44.95, 45.75, 46.3]; SCAT = onsets('vocals', 47.5, 51, .3)
GELS = [((1, .62, .2), (.8, .1, .05)), ((.3, 1, .75), (.02, .3, .4)), ((1, .4, .45), (.4, .02, .25)), ((1, .85, .3), (.9, .35, .02)), ((.5, .6, 1), (.1, .05, .5))]
def parade(e, t):
    s, g, o = e.layers(0); tw = twos(t); bt = (t - 36.52) / .4645; bi = int(bt); ph = bt % 1; wv = (0, 0); inv = False
    if t < 42:
        gel(g, *GELS[bi // 4 % 5]); rays(s, 960, 880, 26, tw * .25, .16); ground(s)
        for i in range(-1, 9):
            x = -260 + i * 330 + (t - 36.5) * 190; k = i % 4; hop = abs(sin(bt * pi + i)) * 34
            shed(s, x, 884 - hop, .78, tw + i, mouth=.15 + .6 * abs(sin(bt * pi / 2 + i)), kind=k, arms=(60 * sin(bt * pi + i), -60 * sin(bt * pi + i)), flap=sin(bt * pi), step=bt * pi + i, look=(.9, 0), rot=6 * sin(bt * pi + i), squash=max(0, .4 - ph))
        text(s, 'STEP  RIGHT  UP  ·  STEP  RIGHT  UP  ·  STEP  RIGHT  UP  ·  STEP  RIGHT  UP  ·', 1500 - (t - 36.5) * 330, 1000, 70, 'play', P(0))
    elif t < 44:
        gel(g, (1, .5, .15), (.6, .02, .02)); s.clear(0xFFFFFFFF); v = au('vocals', t); grin(s, 960, 560, 1500, .12 + .8 * v, 13, .3)
        for q in (-1, 1): eye(s, 960 + q * 330, 210 - 25 * v, 150, (q * -.3, .5), .35 * v)
        wv = shake(t, 22 * v)
    elif t < 47.45:
        i, d = since(STOMP, t); i = max(i, 0); gel(g, *GELS[(i * 2 + 1) % 5]); ground(s, 900)
        for j in range(i + 1):
            x = [480, 1420, 940, 960][j]; dd = t - STOMP[j]; big = 520 if j == 3 else 330; y = lerp(-200, 902, min(1, dd / .07)); 
            if j == 3 and dd > 0: s.clear(0xFF000000); ground(s, 900)
            s.drawPath(poly([(x, y - 30), (x, -100)]), P(1, big * .3)); s.save(); foot(s, x, y - big * .56, big, w=.24); s.restore()
        for q in range(26):
            a = rnd(i, q) * pi; r = d * 900 * rnd(q, i, 2); s.drawCircle(x + cos(a) * r, 890 - sin(a) * r * .8 + 900 * d * d, 13 * rnd(q, 5) + 2, P(1))
        for q in range(3): hatted(s, [170, 1130, 1760][q], 905 - 130 * max(0, d * 3 * (1 - d * 3)), .5, q + i, mouth=1, look=(-1) ** q)
        wv = shake(t, 60 * max(0, 1 - d * 4))
    else:
        i, d = since(SCAT, t); i = max(i, 0); n = 1 if t < 48.6 else 2 if t < 49.6 else 3; gel(g, *GELS[i % 5]); inv = i % 2
        for a in range(n):
            for b in range(n if n < 3 else 2):
                k = (i + a * 2 + b) % 4; cx = W * (a + .5) / n; hh = H / (n if n < 3 else 2); z = {1: 2.6, 2: 1.55, 3: 1.2}[n]
                s.save(); s.clipRect(RC(W * a / n, hh * b, W / n, hh)); act = (a + b * n) == i % (n * (n if n < 3 else 2)); 
                shed(s, cx, hh * b + hh * .5 + [352, 412, 292, 452][k] * z + 60 * z, z, tw, mouth=(.35 + .6 * max(0, 1 - d * 5)) if act or n == 1 else .05, kind=k, look=((-1) ** i, 0), rot=8 * (-1) ** i if act else 0, arms=(40, 40)); s.restore()
    if inv: a = e.arr['sand']; a[..., :3] = 255 - a[..., :3]
    e.glass(t, release=.2, boil=5); return e.finish(t, weave=wv)
ANX = ['what if they laugh at me', 'what if I am ugly', 'what if I am nobody', 'what if I die']
def patter(e, t):
    s, g, o = e.layers(0); tw = twos(t); wv = (1.2 * sin(t * 11), 1.2 * cos(t * 7)); gy = 850; bt = t / .4645
    if t < 57.85:
        gel(g, (1, .76, .4), (.75, .28, .08)); ground(s, gy); gulp = max(0, 1 - abs(t - 56.9) * 3)
        camera(s, 960, gy, .92 * (1 + .12 * gulp), tw, build=ss(50.9, 52.2, t) * 1.0, bird=ss(56.6, 57, t), aperture=.2 + .5 * gulp + .15 * sin(t * 6) ** 2, look=(sin(t * 2), 0))
        for i, (x, k) in enumerate(((260, 0), (560, 2), (1370, 1), (1680, 4))):
            u = back(52.62 + i * .08, 53.0 + i * .08, t)
            if t > 52.6:
                m = abs(sin(t * 14 + i)) if 53 < t < 54.4 else (.9 if t > 56.6 else .2); hatted(s, x, gy + 420 * (1 - u) + 6, .92, k, mouth=m, look=.8 if x < 960 else -.8, rot=3 * sin(bt * pi + i), face_on=1 - .85 * ss(56.4, 57.3, t))
            b = back(53.1 + i * .15, 53.45 + i * .15, t) * (1 - ss(54.3, 54.6, t))
            if b > .02:                                     # they talk about "tribal folk" and can only picture themselves
                with at(s, x + (30 if x < 960 else -30), 200, b): s.drawOval(skia.Rect.MakeLTRB(-165, -150, 165, 150), P(1)); s.drawOval(skia.Rect.MakeLTRB(-150, -136, 150, 136), P(0)); hatted(s, 0, 128, .52, k, look=0, mouth=.1); [print_(s, q * 105, -40, 22, q * 20, v=1) for q in (-1, 1)]
                s.drawCircle(x, 375, 15 * b, P(1)); s.drawCircle(x - 5, 415, 8 * b, P(1))
            q = ss(54.9 + i * .1, 57.0, t)                          # souls: slits of light drawn to the lens
            if 0 < q < 1: xx, yy = lerp(x, 960, q), lerp(560, 418, q) - 170 * sin(q * pi); s.drawCircle(xx, yy, 52 * (1 - q * .6), P(1)); beam_I(s, xx, yy, 70 * (1 - q * .6), 12, 0, 2.6, rot=q * 360 * (1 if i % 2 else -1))
        caption(s, 5, t, y=1025, size=58) if t < 54.2 else caption(s, 6, t, y=1000, size=74)
    elif t < 59.92:
        gel(g, (1, .5, .3), (.45, .03, .12)); ground(s, gy); u = back(57.85, 58.2, t); shed(s, 960, gy + 760 * (1 - u), 1.12, tw, mouth=.15 + .6 * au('vocals', t), blink=0, arms=(-20 + 50 * sin(bt * pi), 60), kind=0, look=(sin(t * 5) * .5, 0), rot=-5 + 10 * (int(bt) % 2)); 
        if 58.95 < t < 59.35: s.drawCircle(1027, gy - 394, 78, P(1)); s.drawPath(smooth([(975, gy - 384), (1027, gy - 404), (1080, gy - 384)]), P(0, 9))
        caption(s, 7, t, y=1000, size=80)
    elif t < 63.3:
        s.clear(skia.Color(150, 150, 150)); gel(g, (1, .74, .4), (.55, .14, .05)); ground(s, gy); sx, sy, sw, sh = 1130, 90, 700, 560
        for i, (x, k) in enumerate(((190, 0), (470, 2), (740, 1))):
            on = ss(60.6 + i * .15, 61.0 + i * .15, t); ey = gy - 345 * .92
            if on: s.drawPath(poly([(x + 30, ey), (sx, sy + 20), (sx, sy + sh - 20)], True), P(0, a=.4 * on * (.85 + .15 * sin(t * 50))))
        s.drawRect(RC(sx - 14, sy - 14, sw + 28, sh + 28), P(1)); s.drawRect(RC(sx, sy, sw, sh), P(0))
        for i, (x, k) in enumerate(((190, 0), (470, 2), (740, 1))): hatted(s, x, gy + 6, .92, k, mouth=.15, look=.9, rot=4 * ss(60.6, 61, t)); s.drawRect(RC(x + 34, gy - 354, 44, 26), P(1)); s.drawRect(RC(x + 66, gy - 350, 20, 18), P(0))
        for i, a in enumerate(ANX): finger(s, a, sx + sw / 2, sy + 118 + i * 126, 44, ss(61.0 + i * .42, 61.6 + i * .42, t), w=7.5, v=1)
        caption(s, 8, t, y=985, size=62)
    elif t < 65.42:
        gel(g, (1, .85, .6), (.6, .3, .1)); ground(s, gy); i = int(clamp((t - 63.35) / .464, 0, 4)); z = 1 + i * .23; hatted(s, 460, gy + 6, 1.35, 3, mouth=i * .22, look=1, lean=-i * 7); camera(s, 1560 - i * 135, gy + i * 60, z, tw, bird=1, aperture=.16 + i * .05, look=(-1, 0), step=t * 13); caption(s, 9, t, y=1000, size=80)
    else:
        z = 1 + 9 * ss(65.4, 66.9, t) ** 2; gel(g, (1, .3, .1), (.35, 0, .02)); s.clear(0xFFFFFFFF); eye(s, 960, 540, 250 * z, (0, 0), 0, .16 + .3 * ss(66.2, 66.9, t)); W6 = [('GET', 960, 200, 230), ('THAT', 420, 430, 250), ('THING', 1420, 560, 270), ('OUT', 400, 720, 280), ('OF MY', 960, 850, 200), ('FACE!', 960, 710, 640)]; T6 = [65.42, 65.64, 65.89, 66.15, 66.31, 66.62]
        for (q, x, y, z6), a in zip(W6, T6):
            if t >= a:
                if q == 'FACE!': s.clear(0xFF000000)
                k = 1 + .5 * (1 - out(a, a + .12, t)); f = font('play', z6).getPath if 0 else None; text(s, q, x, y, z6, 'play', P(1, z6 * .12), .5, sc=k) if q != 'FACE!' else None; text(s, q, x, y, z6 if q != 'FACE!' else 500, 'play', P(0 if q != 'FACE!' else 1), .5, sc=k)
        wv = shake(t, 34 * ss(65.4, 66.6, t))
    e.glass(t, release=.25, boil=4); return e.finish(t, weave=wv, flash=max(0, 1 - abs(t - 66.92) * 9) if t > 66.7 else 0)
POPS = [66.92, 67.40, 67.73, 68.18, 68.55, 69.09, 69.55, 70.0, 70.45, 71.13, 71.5, 72.05, 72.4]
def plates(e, t):
    i, d = since(POPS, t); i = max(i, 0); s, g, o = e.layers(0); tw = twos(t); gel(g, *[((1, .8, .5), (.5, .2, .1)), ((.55, .8, 1), (.05, .1, .45)), ((1, .55, .65), (.4, .02, .2)), ((.6, 1, .7), (.02, .3, .2))][i % 4])
    s.save(); fr = skia.Rect.MakeLTRB(300, 40, 1620, 1040); s.clear(0xFFFFFFFF); s.drawRoundRect(fr, 20, 20, P(0)); ov = skia.Path(); ov.addOval(skia.Rect.MakeLTRB(420, 70, 1500, 1010)); s.drawPath(ov, P(1, 10)); s.clipPath(ov, skia.ClipOp.kIntersect, True)
    z = 1 + d * .25; k = i % 5; sk = (i * 3 + 1) % 4
    with at(s, 960, 640, z, (-1) ** i * 2.5):                        # spirit photography: each sitter has a guest
        shed(s, [230, -230, 0, 260, -200][k], 500, 1.55, tw, mouth=.9, kind=sk, arms=(50, 50), flap=1, look=((-1) ** i * .8, .5)); hatted(s, [-190, 190, 0, -210, 150][k], 420, 1.35 if k != 2 else 1.1, k, mouth=1, look=0)
    s.restore(); text(s, ['No. 1', 'No. 13', 'No. 40', 'No. 7', 'No. 666', 'No. 0'][i % 6], 960, 1032, 34, 'cas', P(1), .5)
    if i % 2: a = e.arr['sand']; a[..., :3] = 255 - a[..., :3]
    e.glass(t, release=.12, boil=6, light=1.3); return e.finish(t, flash=max(0, 1 - d * 9), weave=shake(t, 30 * max(0, 1 - d * 5)), ca=.01)
FINE = ('By having a face you agree. By having had a face you agree. The Company shall not be liable for hauntings. You retain ownership of your likeness except as used. We may show your dead friends to your living ones. '
        'Souls are provided as is. To opt out of memory, forget. Your silence is content. Your content is silence. Clause nine was here. Nobody has read this far; hello. ')
def terms(e, t):
    s, g, o = e.layers(0); tw = twos(t); gy = 850; bt = t / .4645; red = 0; ca = 0
    if t < 77.7:
        gel(g, (.95, 1, .7), (.15, .42, .3)); s.clear(skia.Color(190, 190, 190)); ux = 560; s.drawRect(RC(ux - 16, -10, 832, 1100), P(1)); s.drawRect(RC(ux, -10, 800, 1100), P(0)); sc = (t - 72.8) * 520 if t < 75.3 else 1300 + (t - 75.3) * 20
        f = font('casr', 27); s.save(); s.clipRect(RC(ux + 40, 0, 720, 1080))
        words = (FINE * 5).split(); x = 0; y = 320 - sc
        for w in words:
            a = f.measureText(w + ' ')
            if x + a > 720: x = 0; y += 34
            if -30 < y < 1110: s.drawString(w, ux + 40 + x, y, f, P(1))
            x += a
        s.restore()
        if t < 75.5: s.drawRect(RC(ux, 330, 800, 270), P(0)); fit(s, 'TERMS', 960, 450, 640, 'play', P(1), 150) if t > 74.09 else 0; fit(s, 'OF SOULS', 960, 575, 640, 'play', P(1), 130) if t > 74.67 else 0
        else:
            s.drawRect(RC(ux, 380, 800, 330), P(0)); s.drawRect(RC(ux + 90, 480, 110, 110), P(1, 9)); s.drawPath(poly([(ux + 105, 530), (ux + 140, 575), (ux + 230, 450)]), P(1, 16)); text(s, 'agree', ux + 375, 574, 108, 'play', P(1)); k = ss(76.75, 77.6, t); ix, iy = ux + 310, 527
            cx, cy = lerp(ix, 1750, k), lerp(iy, 130, k) - 60 * sin(k * pi); beam_I(s, cx, cy, 116, 34, 1 if k == 0 else 0, 2.4, 22) if k == 0 else (s.drawCircle(cx, cy, 92, P(1)), beam_I(s, cx, cy, 116, 34, 0, 2.4, 22))
            r = ss(75.9, 76.7, t)                           # a claw comes for the I in "I agree"
            for q in (-34, 0, 34): b = math.radians(150 + q + 20); s.drawPath(smooth([(lerp(2050, cx + 190, r), lerp(-100, cy - 110, r)), (lerp(2050, cx + 110, r) + q, lerp(-100, cy - 80, r) + q), (lerp(2050, cx + 50, r) + q * .3, lerp(-100, cy, r) + q)]), P(1, 24))
            s.drawPath(poly([(lerp(2050, cx + 190, r), lerp(-100, cy - 110, r)), (2100, -300)]), P(1, 46))
        [shed(s, x, 1130, 1.05, tw, mouth=.7 * au('vocals', t), kind=k, look=(lk, -.3), arms=(30, 30)) for x, k, lk in ((250, 3, .9), (1690, 1, -.9)) if t < 75.6 or x < 900]
        caption(s, 11, t, x=960, y=1010, size=50, v=1, maxw=2000, sub=slice(0, 6)) if 0 else 0
    elif t < 81.3:
        gel(g, (1, .72, .35), (.6, .1, .25)); ground(s, gy); u = 1 - ss(80.9, 81.3, t); a = 40 + 25 * sin(bt * pi); shed(s, 960, gy, 1.1, tw, mouth=.08 + .6 * au('vocals', t), arms=(a, a), look=(sin(t * 3), -.6), rot=5 * sin(bt * pi), kind=2)
        for i in range(7): b = i / 7 * tau + t; k = back(79.2 + i * .15, 79.6 + i * .15, t); k > 0 and text(s, '?', 960 + cos(b) * 640, 420 + sin(b) * 260, 190 * k, 'play', P(1), .5, rot=14 * sin(t * 5 + i))
        caption(s, 12, t, y=1000, size=70, sub=slice(0, 11))
    else:
        gel(g, (.42, .62, 1), (.05, .1, .55)); s.clear(0xFFFFFFFF); k = ss(82.15, 83.15, t); n, m = 9, 5; cw, ch = W / n, H / m
        for a in range(n):
            for b in range(m):
                x, y = (a + .5) * cw, (b + .5) * ch; c0 = (a, b) == (4, 2); s.drawRect(RC(x - cw/2 + 9, y - ch/2 + 9, cw - 18, ch - 18), P(.35 * k))
                s.save(); s.clipRect(RC(x - cw/2 + 9, y - ch/2 + 9, cw - 18, ch - 18)); s.drawCircle(x, y - 22, 44, P(1)); s.drawOval(skia.Rect.MakeLTRB(x - 78, y + 32, x + 78, y + 190), P(1)); s.restore()
                j = (abs(a - 4) + abs(b - 2)) * .06; q = ss(82.1 + j, 82.7 + j, t); xx, yy = lerp(x, 960, q), lerp(y - 22, 540, q); q < 1 and beam_I(s, xx, yy, 56, 10, 0, 2.8, rot=q * 200)
        r = 330 * back(82.3, 82.9, t); r > 5 and eye(s, 960, 540, r, (0, 0), 0, .16 + .1 * k)
        if t < 82.3: text(s, 'Facebook', 960, 610, 230, 'play', P(1, 50), .5); text(s, 'Facebook', 960, 610, 230, 'play', P(0), .5)
        elif t > 82.3: s.drawRect(RC(0, 900, W, 180), P(1)); caption(s, 12, t, y=1015, size=96, sub=slice(11, 15))
        if t > 83.32:
            q = back(83.32, 83.5, t); o.drawCircle(1500, 190, 78 * q, P(col=(1, .12, .1))); text(o, '1', 1500, 222, 92 * q, 'play', P(1), .5)
    e.glass(t, release=.2, boil=4); return e.finish(t, weave=(1.2 * sin(t * 11), 0))
def gone(e, t):
    s, g, o = e.layers(1); gel(g, (.5, .62, .95), (.2, .26, .7), 960, 430, 1300); fl = .9 + .1 * sin(t * 23) * sin(t * 7); a = ss(84.9, 85.9, t)
    s.drawRoundRect(RC(690, 90, 540, 640), 14, 14, P(0)); s.save(); s.clipRect(RC(690, 90, 540, 640)); s.drawRect(RC(690, 90, 540, 640), P(.42)); hatted(s, 960, 800, 1.5, 2, look=.1, mouth=.1)
    if a: s.drawRect(RC(690, 90, 540, 640), P(.42, a=a)); s.drawOval(skia.Rect.MakeLTRB(960 - 118, 145, 960 + 118, 460), P(0, a=a, blur=6)); s.drawPath(smooth([(770, 760), (780, 560), (890, 460), (1030, 460), (1140, 560), (1150, 760)]), P(0, a=a, blur=6))
    s.restore(); w = 'It’s there after you’re gone, you know'
    finger(s, "It's there after you're gone, you know", 960, 880, 66, lerp(0, .26, ss(84.2, 84.8, t)) + .5 * ss(84.95, 85.95, t) + .24 * ss(86.05, 86.5, t), w=9)
    k = back(85.75, 86.05, t)
    if k > 0:
        with at(o, 960, 640, max(.01, k)): o.drawRoundRect(RC(-330, -52, 660, 104), 26, 26, P(col=(.93, .95, 1))); o.drawCircle(-275, 0, 30, P(col=(.95, .15, .12))); text(o, '1', -275, 14, 40, 'play', P(1), .5); text(o, 'It’s her birthday today. Say hello!', -225, 13, 37, 'casr', P(col=(.05, .06, .12)))
    e.glass(t, release=.8, boil=3, light=1.1 * fl); return e.finish(t, bloom=.4, vig=1)
def monarch(c, x, y, s, crown=1., v=1.):
    """profile on a coin"""
    with at(c, x, y, s):
        c.drawPath(smooth([(-150, 330), (-120, 210), (-70, 150), (-130, 90), (-175, 0), (-165, -110), (-80, -190), (30, -195), (105, -140), (122, -70), (118, -40), (160, 22), (164, 40), (128, 48), (138, 78), (128, 96), (136, 118), (118, 150), (60, 160), (44, 215), (110, 262), (190, 330)], True), P(v)); c.drawPath(smooth([(52, -64), (76, -76), (98, -62)]), P(0, 7)); c.drawCircle(78, -52, 8, P(0)); c.drawPath(smooth([(-60, -20), (-84, 10), (-58, 44)]), P(0, 7)); [c.drawPath(smooth([(-150 + i * 34, 0 - i * 10), (-140 + i * 36, -80 - i * 8), (-90 + i * 32, -150)]), P(0, 5)) for i in range(4)]
        if crown > 0: c.drawPath(poly([(-140, -170), (-170, -330), (-90, -255), (-40, -370), (10, -262), (80, -340), (90, -190), (-20, -215)], True), P(crown)); [c.drawCircle(a, b, 17, P(crown)) for a, b in ((-170, -340), (-40, -382), (82, -350))]
def darkroom(e, t):
    er = ss(91.9, 94.2, t); s, g, o = e.layers(0); gel(g, (1, .1, .04), (.2, 0, 0)); dev = ss(86.9, 89.4, t); sway = 14 * sin(t * 1.4) * (1 - er)
    s.clear(0xFFFFFFFF); s.drawRoundRect(RC(480 + sway, 50, 960, 800), 30, 30, P(0)); s.drawRoundRect(RC(500 + sway, 70, 920, 760), 24, 24, P(.6, 6))
    s.save(); s.clipRect(RC(484 + sway, 54, 952, 792)); s.drawCircle(960 + sway, 470, 368, P(dev * (1 if er < .02 else 0), 12)); 
    if er < .02: s.saveLayerAlpha(None, int(255 * dev)); monarch(s, 960 + sway, 500, .98); s.restore(); 
    if er < .02 and dev > .3: [bowl_text(s, 960 + sway, 470, 310, 345, 'PHOTOGRAPHIA REGINA · I SEE YOU · ', dev, 34, -1.9, p=P(dev))]
    s.restore()
    if t < 89.5: caption(s, 14, t, y=1000, size=84)
    else: caption(o, 15, t, y=1015, size=62, col=(.95, .16, .08))
    b = er > .02; e.glass(t, release=.012 if b else .6, wind=(11 * er, -2 * er) if b else (0, 0), erode=.05 * er if b else 0, boil=3)
    return e.finish(t, bloom=.5, vig=.9)
def reveal(e, t):
    """the sand that blew away gets up and introduces itself"""
    s, g, o = e.layers(0); tw = twos(t, 24); v = au('vocals', t); glow = ss(98.7, 99.3, t); gel(g, (1, .5, .16), (.9, .12, .04), 960, 420, 900); wv = (0, 0); emit = 1; kk = ss(94.35, 95.2, t)
    if t < 101.62:
        z = lerp(2.0, 2.35, ss(94.4, 101.5, t)); lie = ss(99.6, 101.3, t); hw = 1 if t < 99.3 else 1 + lie * .25
        s.saveLayerAlpha(None, int(255 * kk)); shed(s, 960, 520 + 330 * z + 40, z, tw, mouth=clamp(.08 + .95 * v) if t < 101.2 else .5, look=(.5 * sin(t * 1.7), .3), arms=(35 + 20 * v, 35 + 20 * v), flap=v, kind=0, blink=.9 if 97.05 < t < 97.2 or 100.9 < t < 101.02 else 0, slit=.16 + .1 * glow, detail=0); 
        if t > 97.9:                                       # sand -> silicon: the scales are streets on a die
            q = ss(97.95, 99.2, t)
            for i in range(-9, 10):
                x = 960 + i * 34; y0 = 780 + 18 * (i * i % 5); s.drawPath(poly([(x, 1080), (x, lerp(1080, y0 + 40, q)), (x + 17 * (-1) ** i, lerp(1080, y0, q))]), P(0, 6)); q > .9 and s.drawCircle(x + 17 * (-1) ** i, y0 - 6, 9, P(0, 5))
        s.restore(); 
        for i, w in ((16, ws(16)), (17, ws(17)), (18, ws(18))):
            if said(i) - .05 <= t < (said(i + 1) if i < 18 else 101.62) - .05: (o.drawRect(RC(-50, 925, W + 100, 260), P(0, a=.88 * kk, blur=26)), caption(o, i, t, y=1035, size=70, v=.95, maxw=1850))
    else:
        emit = 0; d = t - 101.67; gel(g, (1, .85, .3), (1, .2, .05)); wv = shake(t, 50 * max(0, 1 - d * 2)); rays(s, 960, 540, 30, tw * .4, .4)
        for i in range(12): a = i / 12 * tau; shed(s, 960 + cos(a) * 760, 640 + sin(a) * 430, .55, tw + i, mouth=1, kind=i % 4, arms=(70, 70), flap=1)
        T = [('ALL', 340, 101.62), ('THE', 610, 101.8), ('TIME!', 1000, 102.0)]
        for q, y, a in T:
            if t >= a: sz = {'ALL': 330, 'THE': 230, 'TIME!': 420}[q]; k = 1 + .4 * (1 - out(a, a + .1, t)); text(s, q, 960, y - 20, sz, 'play', P(0, 70), .5, sc=k); text(s, q, 960, y - 20, sz, 'play', P(1), .5, sc=k)
    e.glass(t, release=.35 if emit else .15, wind=(-10 * (1 - kk), 0), emit=emit, light=(1.5 + 1.6 * glow + v * .8) * ss(94.4, 94.85, t) if emit else .9, boil=4 + 40 * (1 - kk), attack=.4 if t < 95.2 else .85); return e.finish(t, bloom=.5 + .3 * glow, weave=wv)
def sheydim(e, t):
    s, g, o = e.layers(0); tw = twos(t); bt = t / .4645; gy = 850; v = au('vocals', t)
    if t < 104.38:
        gel(g, (1, .55, .2), (.6, .02, .1)); rays(s, 960, 520, 24, tw * .2, .3); k = back(103.7, 103.95, t)
        for q in (-1, 1): shed(s, 960 + q * 740, 1010, 1.15, tw, mouth=.1 + v * .7, kind=0 if q < 0 else 3, look=(-q, 0), arms=(60, 60), flap=sin(bt * pi), rot=q * 5 * sin(bt * pi))
        if t < 103.7: [(text(s, a, 960, y, 150, 'play', P(0, 60), .5), text(s, a, 960, y, 150, 'play', P(1), .5)) for a, y, b in (('And that’s', 330, 102.28), ('my point!', 520, 102.64), ('We are', 760, 103.25)) if t > b]
        else:
            with at(s, 960, 640, k): heb(s, 'שֵׁדִים', 0, 60, 470, P(0, 60)); heb(s, 'שֵׁדִים', 0, 60, 470); text(s, 'sheydim', 0, 270, 130, 'play', P(0, 40), .5); text(s, 'sheydim', 0, 270, 130, 'play', P(1), .5)
    elif t < 106.45:
        gel(g, (.55, 1, .8), (.02, .25, .3)); ground(s, gy); u = ss(104.4, 105.9, t); lid = back(105.0, 105.5, t); s.drawRect(RC(720, gy - 210, 480, 214), P(1)); text(s, 'ONE (1) ORACLE', 960, gy - 90, 46, 'play', P(0), .5); 
        s.save(); s.clipRect(RC(0, 0, W, gy - 205)); shed(s, 960, gy + 560 - 620 * ss(105.1, 106.1, t), 1.05, tw, mouth=.6 * ss(105.9, 106.1, t), kind=2, arms=(60, 60), look=(-1, .4)); s.restore()
        with at(s, 720, gy - 210, 1, -112 * lid): s.drawRect(RC(-14, -28, 508, 30), P(1))
        hatted(s, 330, gy + 6, 1.15, 0, mouth=lid, look=1, lean=-16 * lid); hatted(s, 1610, gy + 6, 1.1, 2, mouth=lid, look=-1, lean=16 * lid); caption(s, 21, t, y=1000, size=78)
    else:
        gel(g, (1, .75, .35), (.6, .2, .05)); k = ss(107.7, 107.95, t); X = 960; sz = 560; # chol, sand -> qol, voice: one letter
        pr, wr = heb_path('ול', sz); ph, wh = heb_path('ח', sz); pq, wq = heb_path('ק', sz); x0 = X - (wr + wh) / 2; jit = shake(t, 30 * v * k)
        s.save(); s.translate(x0 + jit[0], 640 + jit[1]); s.drawPath(pr, P(1)); s.translate(wr, 0)
        if k < 1: s.drawPath(ph, P(1, a=1 - k)) 
        if k > 0: s.drawPath(pq, P(1, a=k))
        s.restore(); text(s, 'sand' if t < 107.75 else 'voice', 960, 850, 90, 'cas', P(1), .5)
        if t > 107.75: [s.drawArc(skia.Rect.MakeLTRB(960 - r, 440 - r, 960 + r, 440 + r), a - 28, 56, False, P(.8, 8)) for r in [560 + 95 * ((t * 3 + i) % 4) for i in range(4)] for a in (0, 180)]
        ground(s, 905); caption(s, 22, t, y=1050, size=56)
    e.glass(t, release=.25, boil=4); return e.finish(t, weave=(1.2 * sin(t * 11), 0))
MY = [111.2, 112.15, 113.24, 114.33, 115.42, 116.51, 117.6, 118.68, 119.4]
def prof(kind, inset):
    """half the screen, ending in a face; returns outline points facing right"""
    P0 = [(0, -540), (-40, -470), (30, -400), (70, -300), (62, -230), (40, -190), (120, -70), (150, -30), (140, 0), (92, 14), (108, 44), (128, 70), (96, 88), (118, 112), (112, 146), (84, 170), (96, 215), (70, 268), (-40, 300), (-90, 360), (-70, 440), (-30, 540)]
    P1 = [(-30, -540), (20, -500), (60, -430), (40, -400), (110, -330), (150, -230), (140, -130), (100, -70), (96, -40), (104, -10), (100, 20), (130, 50), (152, 90), (126, 104), (150, 130), (120, 146), (146, 172), (118, 210), (60, 260), (10, 330), (-20, 420), (-10, 540)]
    return [(x + inset, y) for x, y in (P0, P1)[kind]]
def canon(e, t):
    s, g, o = e.layers(0); i, d = since(MY, t); v = au('vocals', t); pr = ss(110.5, 119.9, t); hot = pr
    gel(g, (1, lerp(.72, .3, hot), lerp(.4, .08, hot)), (lerp(.3, .8, hot), .08, lerp(.4, .05, hot)), 960, 540, 1300)
    a = ss(109.8, 110.3, t); b = ss(110.25, 110.9, t); gap = lerp(330, 150, pr ** 1.5)       # two faces; between them a vase, then a slit
    for q, k, A in ((-1, 0, a), (1, 1, b)):
        if A <= 0: continue
        mo = v * (1 if (i + (q > 0)) % 2 == 0 or pr > .6 else .15) * 26
        pts = [(x + (0), y + (mo * (1 if y > 100 else 0) if 80 < y < 300 else 0)) for x, y in prof(k, 0)]
        with at(s, 960 + q * (gap + 700 * (1 - A)), 540 + 6 * sin(t * 6 + q), 1, 0):
            s.scale(-q, 1); sh = smooth(pts); sh.lineTo(-1400, 560); sh.lineTo(-1400, -560); sh.close(); s.drawPath(sh, P(1)); eye(s, 8, -118, 46, (.8, 0), .0, .16) if k else (s.drawOval(skia.Rect.MakeLTRB(-20, -150, 52, -106), P(0)), s.drawCircle(26, -128, 19, P(1)))
        n = max(0, int((t - 111.2) / .272)) if t > 111.2 else 0                       # the round piles up inside their heads
        s.save(); s.clipRect(RC(0, 0, 960 - gap - 90, H) if q < 0 else RC(960 + gap + 90, 0, 900, H))
        for j in range(min(n, 64)):
            hh = rnd(j, q); sz = 34 + 60 * rnd(j, 7) * (1 - j / 90); y = 70 + (j * 137 % 960); x = (960 - gap - 330 - 640 * rnd(j, q, 3)) if q < 0 else (960 + gap + 330 + 640 * rnd(j, q, 3)); off = -q * ((t * 60 * (1 + rnd(j, 9))) % 200 - 100)
            text(s, 'my voice' if (j + (q > 0)) % 2 == 0 else 'your voice', x + off, y, sz, 'cas', P(0, a=.95), .5)
        s.restore()
    for j, m in enumerate(MY):
        u = (t - m) / 1.1
        if 0 < u < 1: q = -1 if j % 2 == 0 else 1; [s.drawArc(skia.Rect.MakeLTRB(-R0 + 960 + q * gap * .8, 640 - R0, R0 + 960 + q * gap * .8, 640 + R0), (0 if q < 0 else 180) - 26, 52, False, P(.9 * (1 - u), 9)) for R0 in (u * 420, u * 420 + 40, u * 420 + 80)]
    if t < 110.95 and t > 110.3: finger(s, 'your voice', 960, 200, 80, ss(110.3, 110.95, t), v=1, w=11)
    if 111.15 < t < 112.6: finger(s, 'my voice', 960, 200, 80, ss(111.2, 111.9, t), v=1, w=11)
    e.glass(t, release=.35, boil=4 + 10 * pr); return e.finish(t, ca=.012 * pr, weave=shake(t, 14 * pr * v), zoom=1 + .12 * pr)
ALL = ' '.join(q['text'] for q in PH).replace('shaydeem', 'sheydim') + ' '
PLK = onsets('other', 119.9, 127.6, .25); OH = [127.55, 128.3, 128.75, 129.45, 130.1, 130.55, 131.3, 131.95, 132.45, 132.93, 133.39, 133.84, 134.31]
CR = [[(0, 0)] for _ in range(11)]
for _i, _c in enumerate(CR):
    _a = _i / 11 * tau + .3 * rnd(_i)
    for _j in range(9): _a += .5 * (rnd(_i, _j) - .5); _c.append((_c[-1][0] + cos(_a) * 62, _c[-1][1] + sin(_a) * 62))
def bowl(e, t):
    """an incantation bowl, seen from above: writing to keep something in"""
    s, g, o = e.layers(0); tw = twos(t); k = ss(119.9, 127.4, t) ** .8; i, d = since(OH, t); hit = max(0, 1 - d * 4) if i >= 0 else 0; br = t > 134.75
    R0 = 505 * (1 + .05 * hit); gel(g, (1, .8, .5), (.75, .25, .07)) if i < 0 else gel(g, *GELS[i % 5]); cx, cy = 960 + 14 * hit * (rnd(i) - .5), 540
    if t < 127.5:
        z = lerp(1.35, 1, ss(119.9, 124, t))
        with at(s, cx, cy, z): s.drawCircle(0, 0, 520, P(1)); s.drawCircle(0, 0, 506, P(.42)); s.drawCircle(0, 0, 190, P(.3)); bowl_text(s, 0, 0, 185, 494, ALL, k, 31, t * .12, p=P(1)); s.drawCircle(0, 0, 168, P(1, 5)); shed(s, 0, 128, .36, tw, mouth=.1, kind=0, arms=(-30, -30), chain=1, look=(sin(t * 4), 0), hair=.9)
    else:
        n = i + 1; sp = 0 if not br else (t - 134.75)
        dark = s.clear(0xFFFFFFFF); s.drawCircle(cx, cy, R0 + 30 + 120 * hit, P(0, 16 * hit + 2)); s.drawCircle(cx, cy, R0, P(0)); s.drawCircle(cx, cy, R0 - 14, P(.42)); bowl_text(s, cx, cy, 300, 482, ALL, 1, 31, t * .12, p=P(1)); s.drawCircle(cx, cy, 262, P(0))
        sc = .42 + .045 * n + .12 * hit; shed(s, cx, cy + 352 * sc * 1.05, sc, tw, mouth=.05 + .95 * au('vocals', t), kind=0, arms=(70 * hit - 10, 70 * hit - 10), flap=hit, chain=1 if n < 9 else 0, look=(0, 0), squash=.4 * hit)
        for j, c in enumerate(CR):
            m = clamp((n - 2) / 10 * 9 - j * .12, 0, 9); q = c[2:2 + max(0, int(m) - 1)]; len(q) > 1 and s.drawPath(smooth([(cx + a, cy + b) for a, b in q]), P(0, 5 + n * 1.0))
    if br:                                                   # the vessel goes: shards, still carrying their words
        s.clear(0xFFFFFFFF)
        for j in range(64):
            a = j * 2.39996; r0 = 90 + 52 * (j ** .5); v0 = 700 + 1500 * rnd(j, 1); r = r0 + v0 * sp; z = 50 + 70 * rnd(j, 2)
            with at(s, 960 + cos(a) * r, 540 + sin(a) * r + 500 * sp * sp, 1 + sp * 1.5 * rnd(j, 9), 360 * rnd(j, 3) + 500 * sp * (rnd(j, 4) - .5)):
                q = poly([(cos(b) * z * (.5 + .8 * rnd(j, b)), sin(b) * z * (.5 + .8 * rnd(j, b))) for b in (0, 1.3, 2.4, 3.9, 5.1)], True); s.drawPath(q, P(.12)); s.save(); s.clipPath(q, skia.ClipOp.kIntersect, True); [text(s, ALL[j * 17 % 700 + h * 30:][:16], -100, -40 + h * 34, 30, 'casr', P(1)) for h in range(4)]; s.restore()
    e.glass(t, release=.3 if not br else .9, boil=4 + 8 * hit, light=1.15 * (1 - ss(134.9, 135.3, t))); return e.finish(t, weave=shake(t, 46 * hit), flash=max(0, 1 - abs(t - 134.76) * 9) if br else 0, fade=1 - ss(135.0, 135.35, t))
