"""Renderer: skia draws sand/gel/overlay layers, GL turns them into grains of sand on a light table."""
import os, subprocess
import numpy as np, skia, moderngl
# drawing units; K = device pixels per unit (2 -> 4K). Grain, wind and blur are all measured in units, so the look is resolution-independent
W, H = (int(q) for q in os.environ.get('FILM_SIZE', '1920x1080').split('x')); K = int(os.environ.get('FILM_K', 1)); FPS = 24
HERE = os.path.dirname(__file__)
VS = '#version 410\nin vec2 p; out vec2 uv; void main(){uv=p*.5+.5; gl_Position=vec4(p,0,1);}'
FILES = dict(state='state', glass='glass', bright='bright', finish='finish')
CAMDEF = dict(cam=(0, 1.2, -4), tgt=(0, .3, 4), fov=1.2)

class Engine:
    def __init__(s):
        s.w, s.h = w, h = W * K, H * K
        s.ctx = moderngl.create_standalone_context(require=410)
        s.quad = s.ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4'))
        s.progs = {}
        s.arr = {k: np.zeros((h, w, 4), np.uint8) for k in ('sand', 'over')}
        s.arr['gel'] = np.zeros((h // 2, w // 2, 4), np.uint8)
        s.surf = {k: skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeN32Premul(a.shape[1], a.shape[0]), a) for k, a in s.arr.items()}
        s.tex = {k: s.ctx.texture((a.shape[1], a.shape[0]), 4) for k, a in s.arr.items()}
        f = lambda w, h: s.ctx.framebuffer([s.ctx.texture((w, h), 4, dtype='f2')])
        s.st = [f(w, h), f(w, h)]; s.hdr = f(w, h)
        s.b = [f(W // 4, H // 4) for _ in range(2)] + [f(W // 16, H // 16) for _ in range(2)]
        s.out = s.ctx.framebuffer([s.ctx.texture((w, h), 3)])
        for t in [x.color_attachments[0] for x in s.st + [s.hdr] + s.b] + list(s.tex.values()):
            t.repeat_x = t.repeat_y = False; t.filter = (moderngl.LINEAR, moderngl.LINEAR)
        if SWIZ:
            for t in s.tex.values(): t.swizzle = 'BGRA'
        if K > 1: s.hdr.color_attachments[0].filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
        s.fresh = True
    def prog(s, name):
        if name not in s.progs:
            pr = s.ctx.program(VS, open(f'{HERE}/shaders/{name}.frag').read())
            s.progs[name] = (pr, s.ctx.vertex_array(pr, [(s.quad, '2f', 'p')]))
        return s.progs[name]
    def run(s, name, fbo, tex={}, **u):
        pr, va = s.prog(name); fbo.use()
        for i, (k, t) in enumerate(tex.items()):
            if k in pr: t.use(i); pr[k].value = i
        for k, v in u.items():
            if k in pr: pr[k].value = v
        va.render(moderngl.TRIANGLES)
    def layers(s, sand=0.0, gel=(1, .72, .38)):
        """clear and return (sand, gel, over) canvases; sand is grey thickness, all in 1920x1080 units"""
        c = [s.surf[k].getCanvas() for k in ('sand', 'gel', 'over')]
        for x in c: x.restoreToCount(1); x.resetMatrix()
        v = int(255 * sand); c[0].clear(skia.Color(v, v, v)); c[2].clear(0)
        c[1].clear(skia.Color4f(*gel, 1).toColor()); c[0].scale(K, K); c[1].scale(K / 2, K / 2); c[2].scale(K, K)
        return c
    def glass(s, t, wind=(0, 0), release=.45, attack=.85, boil=5, erode=0, grain=1, front=.5, light=1.15, emit=0,
              sandCol=(.42, .2, .07), frontCol=(.16, .11, .07)):
        for k, a in s.arr.items():
            s.tex[k].write(s.flip(a, k))
        a, b = s.st
        s.run('state', b, dict(sandTex=s.tex['sand'], prev=a.color_attachments[0]), res=(W, H), time=t, wind=wind,
              release=release, attack=attack, boil=boil, erode=erode, reset=s.fresh)
        s.fresh = False; s.st = [b, a]
        s.run('glass', s.hdr, dict(state=b.color_attachments[0], gelTex=s.tex['gel'], overTex=s.tex['over']), res=(W, H),
              time=t, grain=grain, front=front, light=light, emit=emit, sandCol=sandCol, frontCol=frontCol)
    def spectrum(s):
        if 'spec' not in s.tex:
            from .draw import AUD
            b = AUD['song_bands'].astype('f4'); T = s.ctx.texture((b.shape[1], b.shape[0]), 1, np.ascontiguousarray(b).tobytes(), dtype='f4'); T.repeat_x = T.repeat_y = False; T.filter = (moderngl.LINEAR, moderngl.LINEAR); s.tex['spec'] = T
            s.lo = s.ctx.framebuffer([s.ctx.texture((W * K // 2, H * K // 2), 4, dtype='f2')]); s.lo.color_attachments[0].repeat_x = s.lo.color_attachments[0].repeat_y = False
        return s.tex['spec']
    def shore(s, t, grain=1., **u):
        """the same sand, lit from the front. 'sand' layer = plan-view relief (.5 flat), 'gel' layer = upright billboard"""
        sp = s.spectrum()
        for k, a in s.arr.items(): s.tex[k].write(s.flip(a, k))
        d = dict(day=.3, sun=(0, .1), plan=(-8., 0., 16., 9.), door=(0., 0., 0., 0.), doorOpen=0., bill=(0., 0., 0., 0.), sea=9., song=0., swash=0., depth=.09, sunI=1., pw=.45, ph=1.05); d.update(CAMDEF); d.update(u)
        s.run('shore', s.lo, dict(relief=s.tex['sand'], billTex=s.tex['gel'], spec=sp), time=t, **d)
        s.run('grainify', s.hdr, dict(src=s.lo.color_attachments[0], overTex=s.tex['over']), res=(W, H), time=t, grain=grain)
    @staticmethod
    def flip(a, k):  # skia is BGRA on little-endian and top-down
        return np.ascontiguousarray(a[::-1])
    def finish(s, t, weave=(0, 0), bloom=.32, vig=.6, expo=1, sat=1, ca=0, grainAmt=.03, flash=0, fade=1, zoom=1, tint=(1, 1, 1)):
        src = s.hdr.color_attachments[0]
        if K > 1: src.build_mipmaps(0, 1)
        s.run('bright', s.b[0], dict(src=src), first=True)
        for i, m in ((0, 4), (2, 16)):
            if i: s.run('bright', s.b[2], dict(src=s.b[0].color_attachments[0]), first=False, dir=(0, 0))
            for _ in range(2):
                s.run('bright', s.b[i+1], dict(src=s.b[i].color_attachments[0]), first=False, dir=(m / W, 0))
                s.run('bright', s.b[i], dict(src=s.b[i+1].color_attachments[0]), first=False, dir=(0, m / H))
        s.run('finish', s.out, dict(src=src, b1=s.b[0].color_attachments[0], b2=s.b[2].color_attachments[0]), res=(W, H),
              time=t, weave=weave, bloom=bloom, vig=vig, expo=expo, sat=sat, ca=ca, grainAmt=grainAmt, flash=flash, fade=fade, zoom=zoom, tint=tint)
        return np.frombuffer(s.out.read(components=3, alignment=1), np.uint8).reshape(s.h, s.w, 3)[::-1]
SWIZ = skia.kN32_ColorType == skia.kBGRA_8888_ColorType
