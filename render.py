"""render.py sheet OUT t0 t1 n | render.py clip OUT f0 f1 | render.py all [workers]"""
import sys, os, subprocess, time
import numpy as np
from film.engine import Engine, FPS, W, H, K
from film import timeline as TL
SEG = 'build/seg' if K == 1 else 'build/seg4k'
def run(e, f0, f1, warm=10):
    for f in range(max(0, f0 - warm), f1):
        im = TL.frame(e, f / FPS)
        if f >= f0: yield f, im
def sheet(out, ts, cols=4):
    from PIL import Image
    e = Engine(); T = []
    for t in ts:
        f = int(round(t * FPS)); e.fresh = True
        for _, im in run(e, f, f + 1, 4): T.append(im[::3, ::3] if 0 else np.array(Image.fromarray(im).resize((640, 360), Image.LANCZOS)))
    while len(T) % cols: T.append(np.zeros_like(T[0]))
    Image.fromarray(np.vstack([np.hstack(T[i:i+cols]) for i in range(0, len(T), cols)])).save(out)
def clip(out, f0, f1):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W*K}x{H*K}', '-r', str(FPS), '-i', '-', *(['-c:v', 'libx264', '-preset', 'fast', '-crf', '17'] if K == 1 else ['-c:v', 'hevc_videotoolbox', '-b:v', '95M', '-tag:v', 'hvc1']), '-pix_fmt', 'yuv420p', '-g', '24', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', out], stdin=subprocess.PIPE)
    e = Engine(); t0 = time.time()
    for f, im in run(e, f0, f1): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(out, f1 - f0, 'frames', round(time.time() - t0, 1), 's', flush=True)
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'sheet':
        if len(sys.argv) == 6 and sys.argv[5].isdigit(): a, b, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); ts = [a + (b - a) * (i + .5) / n for i in range(n)]
        else: ts = [float(x) for x in sys.argv[3].split(',')]
        sheet(sys.argv[2], ts)
    if m == 'clip': clip(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    if m == 'all':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 2; N = int(TL.END * FPS); step = 480; os.makedirs(SEG, exist_ok=True)
        jobs = [(f'{SEG}/{i:03d}.mp4', a, min(N, a + step)) for i, a in enumerate(range(0, N, step))]; live = []
        if len(sys.argv) > 3: jobs = [jobs[int(q)] for q in sys.argv[3].split(',')]
        while jobs or live:
            live = [q for q in live if q.poll() is None]
            while jobs and len(live) < n: o, a, b = jobs.pop(0); live.append(subprocess.Popen([sys.executable, 'render.py', 'clip', o, str(a), str(b)]))
            time.sleep(.2)
        open(f'{SEG}/list.txt', 'w').write('\n'.join(f"file '{f}'" for f in sorted(os.listdir(SEG)) if f.endswith('.mp4') and not f.startswith('._')))
        os.makedirs('out', exist_ok=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{SEG}/list.txt', '-i', 'build/song.mp3', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', f'out/shedim_{"master" if K == 1 else "4k"}.mp4'], check=True); print('done')
