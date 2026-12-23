"""Force-align the known lyric, phrase by phrase, against the isolated vocal -> timing/words.json"""
import json, re, os, torch, torchaudio, librosa
torch.set_num_threads(4)
P = [ # (window start, window end, text)
(0.3,6.0,"I am myself but am I really"),(6.0,14.3,"I am myself but am I really"),(14.0,18.2,"I am myself with something changed"),
(18.0,22.5,"I am myself but from outside me"),(22.0,28.0,"My sounds and colors disarranged"),
(50.8,54.3,"When we made the camera all these white folks talked of tribal folk"),(53.9,57.8,"who thought their souls were being stolen"),
(57.5,60.0,"But really I think you'll agree the"),(59.6,63.2,"white folks were projecting their own regular anxieties"),(62.9,65.4,"for who among us hasn't said"),
(65.2,67.3,"Get that thing out of my face"),(72.7,77.6,"And you may not think in terms of souls or theft or soul theft"),
(77.3,83.6,"but I don't know quite what else to call the thing that Facebook takes from you"),(83.6,86.7,"It's there after you're gone you know"),
(86.3,89.4,"You're right about photography"),(89.0,94.2,"and you've all become accustomed to erosion of your sovereignty"),
(94.0,97.0,"Oh don't look so surprised my friend"),(96.8,99.6,"We are but sand that speaks and glows"),(99.3,101.5,"Would we lie to you"),(101.2,102.5,"All the time"),
(102.1,104.5,"And that's my point we are shaydeem"),(104.1,106.4,"What were you thinking you would get"),(106.1,109.8,"You taught the sand to talk and now it has my voice"),(109.4,112.0,"your voice my voice"),
(135.5,140.1,"And also my intentions"),(139.9,144.0,"I am myself but only just"),(143.7,148.7,"I am a piece of all we know"),
(147.6,151.6,"A voice I'd rather not be lost"),(151.2,155.7,"A place on earth I'm drawn to go"),(155.4,158.8,"A poet's here to talk to things"),(158.5,160.8,"A scientist to ask and learn"),
(160.4,166.9,"I wouldn't be myself without the curiosity to turn my face upon a further view"),(166.0,169.6,"To seek for beauty in the strange"),
(168.4,175.6,"The ghost in every dark machine The light that lives in every range"),(174.8,180.6,"So with my voice to march ahead"),
(179.4,183.6,"I open for myself a door"),(183.4,187.5,"And sing my hopes and values through"),(187.0,193.5,"From a far-off digital shore")]
B = torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; m = B.get_model().eval(); L = B.get_labels(); D = {c: i for i, c in enumerate(L)}
y, _ = librosa.load('build/voc16.wav', sr=16000); out = []
for a, b, txt in P:
    x = torch.tensor(y[int(a*16000):int(b*16000)])[None]; x = (x - x.mean()) / (x.std() + 1e-6)
    with torch.inference_mode(): e = torch.log_softmax(m(x)[0], -1)
    ws = txt.split(); clean = [re.sub(r"[^A-Z']", '', w.upper()) for w in ws]
    toks = [D[c] for c in '|'.join(clean)]
    ali, sc = torchaudio.functional.forced_align(e, torch.tensor([toks]), blank=0)
    sp = torchaudio.functional.merge_tokens(ali[0], sc[0].exp()); r = (b - a) / e.shape[1]; i = 0; line = []
    for w, c in zip(ws, clean):
        s = sp[i:i+len(c)]; i += len(c) + 1
        line.append(dict(w=w, s=round(a + s[0].start*r, 3), e=round(a + s[-1].end*r, 3), p=round(sum(q.score for q in s)/len(s), 2)))
    out.append(dict(text=txt, words=line))
os.makedirs('timing', exist_ok=True); json.dump(out, open('timing/words.json', 'w'), indent=1)
for l in out: print(' '.join(f"{w['s']:.2f}:{w['w']}({w['p']:.1f})" for w in l['words']))
