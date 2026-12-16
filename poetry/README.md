# Har Dua Mein — poetry with voice and motion graphics

A four-couplet Hinglish nazm, read aloud by a neural Hindi voice over an original
ambient score, with the words revealed as they are spoken. Runs 63 seconds.

| File | What it is |
|---|---|
| `har-dua-mein.mp4` | Vertical video, 1080×1920, for Reels, Shorts and Status |
| `har-dua-mein-landscape.mp4` | Landscape video, 1920×1080, for YouTube and desktop |
| `index.html` | Live player: open it in a browser and press **Sunein · Listen** |

## The poem

> Kuch log dil mein is tarah utar jaate hain,
> Jaise phool khushboo mein bikhar jaate hain.
>
> Na unse roz baat hoti hai, na mulaqat,
> Magar woh har dua mein yaad aa jaate hain.
>
> Humne khamoshi ko bhi apna hunar bana liya,
> Jo dard lafzon mein na keh sake, use dua bana liya.
>
> Duniya samajhti rahi ke hum badal gaye hain,
> Hum toh bas waqt ke saath sambhal gaye hain. ❤️

## Scenes

| | Imagery | Palette |
|---|---|---|
| Title | A heart drawn in gold; the title written out by a spark | Night violet |
| I | Falling rose petals and golden trails of fragrance | Rose and wine |
| II | A crescent moon, lanterns rising like prayers | Indigo |
| III | Silence: a still candle, slow ripples on dark water | Deep teal |
| IV | Time: a clock ring sweeping, sand drifting, the sun rising | Dusk to dawn |
| End | The heart fills with colour, gold motes rise | Night rose |

Each word blurs into focus and glows gold while it is spoken. The Devanagari
for each line fades in beneath it.

## Voice and music

- **Voice:** Microsoft Edge neural TTS, `hi-IN-MadhurNeural`, slowed to −18% with
  pitch −6 Hz. The voice reads a Devanagari copy of each line, which gives better
  pronunciation (ख़, क़, ज़). Each Roman line has the same number of words as its
  Devanagari copy, so the voice's word timings map one-to-one onto the text on screen.
- **Music:** written in code, so nothing is licensed or copied. It is a
  tanpura-like Pa–Sa drone in D, a slow pad, and a sparse soft-piano motif,
  with reverb. The music dips about 8 dB under each spoken line.
- **Mix:** each voice clip is high-passed, trimmed of the TTS padding and set to
  the same loudness. Word timings are anchored to where the voice actually starts.
  The final track is normalised to −15 LUFS.

## Rebuild

```bash
pip install edge-tts numpy
python3 build/tts.py        # voice lines + word timings  -> audio/lines/
python3 build/compose.py    # timeline.js + mixed audio   -> audio/poem.mp3
node build/render.js har-dua-mein.mp4 1080 1920 30
node build/render.js har-dua-mein-landscape.mp4 1920 1080 30
```

Rendering needs Node, Playwright with Chromium, and ffmpeg. To try another
voice, run `VOICE=ur-IN-SalmanNeural python3 build/tts.py`. Behind a
TLS-intercepting proxy, set `EXTRA_CA=/path/to/ca.pem`.

To change the poem, edit `build/poem.py`, keeping the Roman and Devanagari
word counts equal. Then run the steps above again.
