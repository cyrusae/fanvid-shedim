# Phantasmoplasm and the Shedim: a phantasmagoria in sand

A music video rendered entirely from code. Everything on screen is sand.

## The idea

*Shedim* are the spirits of Jewish folklore. Three facts about them shaped the film:

- **You find them with sifted ash.** Scatter it round your bed, says the Talmud (Berakhot 6a), and in the morning
  you will see something like the footprints of a rooster. So the spirit has rooster feet, and is often present only as tracks.
- **People tried to trap them in writing.** Mesopotamian households buried clay bowls, inscribed in a spiral around a drawing
  of the bound demon, under their thresholds. The bowl here is inscribed with this song's own lyrics. The shed's design
  (frontal, ringed eyes, wild hair, bird feet, shackles) follows those bowl drawings.
- **Sand and voice are one letter apart.** חול (*chol*, sand) becomes קול (*qol*, voice). "You taught the sand to talk"
  is a one-letter edit, and the film performs it on the word "talk".

**Act I (0:00–2:15)** is backlit sand on glass: magic lantern, puppets, irony. The light is behind everything, so everyone is a
silhouette. "White folks talked of tribal folk" shows only the talkers, who can picture nothing but themselves.
**Act II (2:15–3:39)** is the same sand lit from the front. The table was a beach all along.
Then a curtain call, back on the glass.

One shape runs through all of it: **the letter I**, a slit of light. It is the pronoun, the pupil, the camera's aperture, the soul,
the gap between two faces, the sun on the water. On "I open for myself a door", it opens.

## How it works

| | |
|---|---|
| `film/draw.py` | vector vocabulary: the cast, finger-writing, playbill type, shaped Hebrew, spiral inscriptions |
| `film/act1.py`, `film/act2.py` | the scenes, as functions of time |
| `film/shaders/state.frag`, `glass.frag` | a persistent sand bed (wind, erosion, smearing) and three layers of grains over coloured light |
| `film/shaders/shore.frag`, `grainify.frag` | raymarched beach, sea and door, re-laid in grains. Writing and footprints are real relief |
| `timing/words.json` | word-level lyric timing, force-aligned to the isolated vocal |
| `tools/` | alignment, audio features, photosensitivity check |

The sea in the finale is the song's spectrogram: each swell is a moment that has already been sung, travelling away.
The mountains on "every range" are its live spectrum.

## Rebuild

```sh
source .envrc                      # venv lives on the internal disk; this drive is exFAT
uv sync --group align
uv run python tools/stems.py "Phantasmoplasm and the Shedim (version 3c) (1).mp3"   # demucs stems -> build/
uv run python tools/features.py    # -> build/features.npz
uv run python tools/align.py       # -> timing/words.json
uv run python render.py all 3      # ~5 min on an M1 -> out/shedim_master.mp4
FILM_K=2 uv run python render.py all 2   # native 4K, ~6 min -> out/shedim_4k.mp4
uv run python short.py render      # vertical director's commentary (needs out/shedim_master.mp4)
uv run python render.py sheet build/x.png 10,42.5,183   # contact sheet at given times
uv run python tools/flash.py out/shedim_master.mp4
```
