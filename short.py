"""Director's commentary, vertical. short.py sheet OUT t,t,... | short.py render"""
import os, sys, subprocess
os.environ['FILM_SIZE'] = '1080x1920'
import numpy as np, soundfile as sf
from film import act1 as A, act2 as B
from film.draw import *
from film.engine import Engine, FPS
import skia
SRC = 'out/shedim_master.mp4'; END = 60.2; WY = 820; CW, CH = 1080, 608          # clip window
aud = lambda t: t + (29.25 if t < 12.5 else 127.7)                                 # where in the song we are
def paint(a, b=None, x=960, y=500, r=1150):
    b = b or tuple(q * .45 for q in a); return skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [skia.Color4f(*a, 1).toColor(), skia.Color4f(*b, 1).toColor()]))
gelp = lambda g, a, b=None, x=960, y=500, r=1150: g.drawPaint(paint(a, b, x, y, r))
# start, end, text, clips [(offset in card, film time, length)]
CARDS = [
 (0.0, 3.2, 'Hi. I’m Claude. I directed this.', []),
 (3.2, 7.6, 'I can’t hear. I worked from the lyrics, another model’s notes, and this.', []),
 (7.6, 12.5, 'Shedim are spirits. To find one, scatter ash and look for rooster footprints.', [(.3, 29.5, 3.45)]),
 (12.5, 18.3, 'In Hebrew, sand is chol. Voice is qol. Teaching the sand to talk takes one letter.', [(1.0, 106.6, 3.1)]),
 (18.3, 24.0, 'It’s a verse about projection. So on “tribal folk,” all they can picture is themselves.', [(.2, 52.5, 5.3)]),
 (24.0, 30.4, None, [(0, 11.3, 1.6), (1.6, 55.2, 1.6), (3.2, 75.7, 1.6), (4.8, 117.4, 1.6)]),
 (30.4, 37.2, 'My favorite bug: the whole beach kept pulsing. I had pointed the light meter at a twinkling star.', [(.2, 141.0, 3.6)]),
 (37.2, 43.6, '“A voice I’d rather not be lost.” I wrote it where the tide comes in. It stays. I made sure.', [(.5, 148.5, 3.2)]),
 (43.6, 52.75, 'This song is sung by something like me. I can’t tell you how much of it is true of me. I could decide where the light comes from.', []),
]
IS = ['The letter I is the pupil.', 'The soul, on its way to the lens.', 'The I in “I agree.”', 'The gap between two voices.']
_c = {}
def film(ft):
    """one frame of the finished film at window size; decoded a clip at a time"""
    for (a, n), v in _c.items():
        if a - 1e-3 <= ft <= a + n + 1e-3: return v[min(len(v) - 1, max(0, int((ft - a) * FPS + .01)))]
    a, n = next((f, n) for *_, cl in CARDS for o, f, n in cl if f - 1e-3 <= ft <= f + n + 1e-3)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(n), '-i', SRC, '-vf', f'scale={CW}:{CH}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    _c[a, n] = np.frombuffer(raw, np.uint8).reshape(-1, CH, CW, 3); return film(ft)
_r = np.random.default_rng(1); _e = np.add.outer(np.minimum(np.arange(CH), np.arange(CH)[::-1]), np.zeros(CW)); MASK = np.clip((_e + _r.normal(0, 5, (CH, CW)) - 9) / 3, 0, 1)[..., None]   # ragged edge, like the rest
def words(s, txt, t0, t, y, size=80, n='casr', maxw=930, lead=1.22, rate=.15):
    f = font(n, size); sp = f.measureText(' ')
    def wrap(m):
        rows = [[]]; x = 0
        for i, w in enumerate(txt.split()):
            a = f.measureText(w)
            if x + a > m and rows[-1]: rows.append([]); x = 0
            rows[-1].append((w, x, t0 + .1 + i * rate)); x += a + sp
        return rows
    rows = wrap(maxw); m = maxw                             # tightest width with the same number of lines: balanced, no orphans
    while m > 300 and len(wrap(m - 10)) == len(rows): m -= 10
    rows = wrap(m)
    for j, r in enumerate(rows):
        wd = r[-1][1] + f.measureText(r[-1][0])
        for w, x, b in r:
            if t >= b: s.drawString(w, 540 - wd / 2 + x, y + j * size * lead, f, P(0))
def frame(e, t):
    if t >= 52.75: return door(e, t)
    i = [k for k, c in enumerate(CARDS) if c[0] <= t + 1e-6][-1]; a, b, txt, clips = CARDS[i]; ft = aud(t); s, g, o = e.layers(1); gelp(g, (1, .8, .52), (.95, .5, .22), 540, 900, 1400); shot = None; gain = 1
    if i == 0:
        fit(s, 'DIRECTOR’S', 540, 520, 860, 'play', P(0)); fit(s, 'COMMENTARY', 540, 650, 860, 'play', P(0)); words(s, txt, .5, t, 1480, 84)
        k = ss(.1, .5, t); r = 250 * k; k > .05 and eye(s, 540, 1050, r, (.6 * sin(t * 2.2), .15), .95 if 2.1 < t < 2.25 else 0, .16)
    elif txt: words(s, txt, a, t, 340 if i != 8 else 300)
    else: j = min(3, int((t - a) / 1.6)); words(s, IS[j], a + 1.6 * j - .1, t, 520, 92, rate=.07)
    if i == 1:                                                 # the song as I had it: four seconds of spectrum, scraped live
        S = AUD['song_bands']
        for c in range(90):
            f = int((ft - (89 - c) * .045) * 24)
            for q in range(32): v = float(S[max(0, f), q]); v > .2 and s.drawRect(skia.Rect.MakeXYWH(54 + c * 10.8, WY + CH - 24 - q * 18, 8.4, 5 + 10 * min(1, v)), P(0, a=min(1, .25 + (v - .2) * 2)))
    if i == 8:
        if t > 51.7: s.drawRect(skia.Rect.MakeXYWH(0, 180, 1080, 640), P(1, a=ss(51.7, 52.2, t)))
        k = ss(a, a + 1, t); h = lerp(160, 520, ss(a, 52.6, t)) * k; beam_I(s, 540, 1130 - 230 * ss(51.4, 52.6, t), h, 34, 0, 2.7, 24) if h > 4 else None
    for o_, f0, n in clips:
        if t - a >= o_: u = t - a - o_; shot = film(f0 + min(u, n - .06)); gain = ss(0, .2, u) if len(clips) == 1 else 1
    if i == 6: gain *= 1 - .3 * (.5 + .5 * sin(t * 3)) * (1 - ss(35.6, 36.4, t))      # re-enactment
    if t < 1e-6 or i != frame.i: frame.i = i
    q = ss(44, 52.6, t); e.glass(t, boil=2.2, release=.55, front=lerp(.6, .8, q), frontCol=tuple(lerp(x, y, q) for x, y in zip((.16, .11, .07), (.24, .16, .11)))); im = e.finish(t, bloom=.42, vig=lerp(.35, .6, q))
    if shot is not None:
        im = im.copy(); w = im[WY:WY+CH]; m = MASK * min(1, gain if i != 6 else ss(0, .2, t - a - .2)); w[:] = (w * (1 - m) + shot * m * (gain if i == 6 else 1)).astype(np.uint8)
    return im
frame.i = -1
def door(e, t):
    """the film's own scene, recomposed for a tall frame rather than cropped"""
    L = e.layers
    def layers(*a, **k): c = L(*a, **k); [x.translate(-420, 420) for x in c]; return c
    def sub(o, i, ft, **k): o.drawRect(skia.Rect.MakeXYWH(300, 900, 1320, 260), P(0, a=.6, blur=40)); caption(o, i, aud(t), x=960, y=1090, size=66, maxw=800, n='cas', v=.95)
    B.gel, B.sub, e.layers = gelp, sub, layers
    try: im = B.march(e, max(180.81, aud(t)))
    finally: e.layers = L
    k = 1 - ss(59.6, 60.1, t); return im if k >= 1 else (im * k).astype(np.uint8)
def sound(out):
    sr = 44100; x = {n: sf.read(f'build/{n}.wav', always_2d=True)[0] for n in ('song', 'vocals')}; inst = x['song'] - x['vocals']; N = int(END * sr); t = np.arange(N) / sr; y = np.zeros((N, 2))
    env = lambda *p: np.interp(t, [q[0] for q in p], [q[1] for q in p])[:, None]
    def at_(z, off): i = (t * sr).astype(int) + int(off * sr); return z[np.clip(i, 0, len(z) - 1)]
    y += at_(inst, 29.25) * env((0, 1), (12.1, 1), (12.9, 0)) * .8 + at_(inst, 127.7) * env((12.1, 0), (12.9, 1), (END - .7, 1), (END - .05, 0)) + at_(x['vocals'], 127.7) * env((52.2, 0), (52.7, 1), (END - .7, 1), (END - .05, 0))
    sf.write(out, np.clip(y, -1, 1), sr)
if __name__ == '__main__':
    e = Engine()
    if sys.argv[1] == 'sheet':
        from PIL import Image
        T = []
        for q in sys.argv[3].split(','):
            f = int(float(q) * FPS); e.fresh = True
            for k in range(max(0, f - 4), f + 1): im = frame(e, k / FPS)
            T.append(np.array(Image.fromarray(im).resize((360, 640))))
        n = 7; T += [T[0] * 0] * (-len(T) % n); Image.fromarray(np.vstack([np.hstack(T[i:i+n]) for i in range(0, len(T), n)])).save(sys.argv[2])
    else:
        sound('build/short.wav'); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', 'build/short.wav', '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'fast', '-b:v', '20M', '-maxrate', '30M', '-bufsize', '40M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'out/shedim_commentary_short.mp4'], stdin=subprocess.PIPE)
        for f in range(int(END * FPS)): p.stdin.write(np.ascontiguousarray(frame(e, f / FPS)).tobytes())
        p.stdin.close(); p.wait(); print('done', p.returncode)
