"""stems.py SONG.mp3 -> build/{song.mp3,song.wav,vocals,drums,bass,other}.wav + voc16.wav"""
import shutil, subprocess, sys, os, soundfile as sf, torch
from demucs.apply import apply_model
from demucs.pretrained import get_model
os.makedirs('build', exist_ok=True); shutil.copyfile(sys.argv[1], 'build/song.mp3')
ff = lambda *a: subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
ff('-i', 'build/song.mp3', '-map', '0:a', '-ar', '44100', 'build/song.wav')
m = get_model('htdemucs').eval(); x, sr = sf.read('build/song.wav', always_2d=True); w = torch.tensor(x.T, dtype=torch.float32)
mu, sd = w.mean(), w.mean(0).std(); dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
o = apply_model(m, ((w - mu) / sd)[None], device=dev, shifts=1)[0] * sd + mu
for n, s in zip(m.sources, o): sf.write(f'build/{n}.wav', s.cpu().numpy().T, sr)
ff('-i', 'build/vocals.wav', '-ar', '16000', '-ac', '1', 'build/voc16.wav')
