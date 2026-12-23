"""Per-frame (24 fps) audio features for every stem -> build/features.npz"""
import numpy as np, librosa
FPS = 24; SR = 44100; N = int(237.48 * FPS) + 1
t = np.arange(N) / FPS; F = {}
def at(x, hop):
    return np.interp(t, np.arange(len(x)) * hop / SR, x)
hop = 441
for n in ['vocals', 'drums', 'bass', 'other', 'song']:
    y, _ = librosa.load(f'build/{n}.wav', sr=SR, mono=True)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
    f = librosa.fft_frequencies(sr=SR, n_fft=2048)
    rms = np.sqrt((S ** 2).mean(0)); rms /= np.percentile(rms, 99.5)
    F[n] = at(np.clip(rms, 0, 1.3), hop)
    flux = np.maximum(0, np.diff(np.log1p(20 * S), axis=1, prepend=0)).mean(0)
    F[n + '_on'] = at(np.clip(flux / np.percentile(flux, 99.5), 0, 1.5), hop)
    F[n + '_cent'] = at((S * f[:, None]).sum(0) / (S.sum(0) + 1e-6), hop)
    if n in ('vocals', 'song'):
        e = np.geomspace(60, 12000, 33)
        B = np.array([S[(f >= a) & (f < b)].mean(0) if ((f >= a) & (f < b)).any() else S[np.argmin(abs(f - a))] for a, b in zip(e, e[1:])])
        B = np.clip(np.log1p(B * 4) / np.percentile(np.log1p(B * 4), 99.5), 0, 1.2)
        F[n + '_bands'] = np.stack([at(b, hop) for b in B], 1)
    on = librosa.onset.onset_detect(y=y, sr=SR, hop_length=hop, units='time', backtrack=False)
    F[n + '_onsets'] = on
np.savez('build/features.npz', **F)
print({k: v.shape for k, v in F.items()})
