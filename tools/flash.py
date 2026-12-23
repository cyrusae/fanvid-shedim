"""Photosensitivity check on the finished file: opposing luminance swings >=10% (dark side < .8) per rolling second, over >=25% of the frame."""
import subprocess, sys, numpy as np
f = sys.argv[1] if len(sys.argv) > 1 else 'out/shedim.mp4'; w, h = 64, 36
b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={w}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
v = np.frombuffer(b, np.uint8).reshape(-1, h * w, 3) / 255.; L = (np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4) * [.2126, .7152, .0722]).sum(2); np.save('build/lum.npy', L) if len(sys.argv) < 3 else None
n = len(L); T = np.zeros((n, h * w), np.int8); ext = L[0].copy(); d = np.zeros(h * w)     # per-cell zigzag turning points
for i in range(1, n):
    x = L[i]; up = (x - ext >= .1) & (ext < .8) & (d <= 0); dn = (ext - x >= .1) & (x < .8) & (d >= 0)
    T[i] = up.astype(np.int8) + dn; d = np.where(up, 1, np.where(dn, -1, d)); ext = np.where(up | dn, x, np.where(d > 0, np.maximum(ext, x), np.where(d < 0, np.minimum(ext, x), ext)))
c = np.vstack([np.zeros((1, h * w)), T.cumsum(0)]); k = 24; fl = (c[k:] - c[:-k]) / 2                 # flashes = pairs of transitions
bad = (fl > 3).mean(1) >= .25; t = np.arange(len(bad)) / 24; runs = []
for q in t[bad]:
    if runs and q - runs[-1][1] < .3: runs[-1][1] = q
    else: runs.append([q, q])
print('frames', n, '| over 3 flashes/s on >=25% of frame:', [(round(a, 2), round(b + 1, 2)) for a, b in runs] or 'none')
