# Beef Cafe Generator

Lounge muzak synthesised from scratch in code, set against generated noise, with a singer that spells words like BEEF CAFE in note names: B is sung "bee" on the note B.

**Play it live:** [samtreesandbushes.github.io/beef-cafe-generator](https://samtreesandbushes.github.io/beef-cafe-generator/)

## Live coding

`index.html` is a small live-coding page that runs in the browser with the Web Audio API. Edit the code and press **Ctrl/Cmd + Enter** to update the music while it plays.

```js
bpm(96)
chords("Fmaj7 Em7 Dm7 G7  Bbmaj7 Am7 Gm7 C9")
bass("bossa")      // "bossa", "walk" or "off"
vibes(0.8)         // melody density
shaker(1)
noise(0.45)        // noise layer level
splice(0.35)       // chance each beat is cut to a noise burst
crush(0.2)         // bitcrush the muzak
sweep(1.5)         // speed of the noise filter sweep
alternate(1)       // muzak and noise take turns, 1 bar each
```

Presets, each with a short description on the page:

- **lounge**: just the muzak
- **muzak-noise-core**: muzak on top, with noise creeping in underneath and the odd beat cut out
- **noise-muzak-core**: noise on top, with the muzak only surfacing in fragments
- **overlay**: a steady wash of noise over the whole tune
- **spliced**: muzak and noise taking turns, a bar of each
- **spliced fast**: taking turns every half beat
- **hello lounge**: the lounge with your voice sample dropped in
- **stutter**: beats of muzak randomly swapped for bursts of noise
- **wreck**: everything at once

The page also has:

- **Voice sample**: record two seconds from your microphone (say hello) or load a sound file; it is saved in your browser and can be downloaded, and `voice(0.2)` drops it into the track, played pure: dry and at its recorded pitch
- **Note-name singer**: a small formant synthesiser that sings letters A to G as their own names at their own pitch (B is sung "bee" on the note B). Type a word, pick from a dropdown of 202 words and phrases spelled only with A to G, or make a random phrase. Voices: bass, tenor, alto, soprano, child, robot, whisper, choir, and **my voice**: record yourself saying each letter A to G and the page tunes each recording to its note. **Say it** speaks the phrase: in **My voice**, from a recording you make of yourself saying that phrase (saved in your browser, and usable in the track and exports), or in one of your browser's built-in voices (spoken, not on the notes, and not recordable). Picking a word from the dropdown only fills it in; nothing plays until you press Sing it or Say it. It can sing on its own ("Voice only") or loop in the track with `sing("beef cafe")`, `singvoice()`, `singrate()` and `muzak(0)` / `noiseon(0)`.
- **Export WAV / album** (button at the top): renders the current code to a WAV file faster than real time, at 30 s, 1, 2, 3 or 5 minutes or a custom length; or renders an album of 4 to 12 variations on the current code (different seeds, nudged tempo and mix, optionally different keys) as a .zip with a track list. Track titles are made from note-letter words.
- **Record live**: records what you hear and gives you a WAV file to download
- **Randomise**: writes random settings into the code
- **Copy link**: a link that opens the page with your code
- **Insect visuals**: 1, 4, 9 or 16 loops of invertebrates from [GenerativeFilm](https://github.com/samtreesandbushes/GenerativeFilm/tree/main/insect-loops). A loop changes every bar, splices flash and noise grinds the picture. There is a full-screen option.
- Colour schemes (Lounge, Lounge pink, Pool, Mono) and a dark mode
- Cows, on by default: grazing in the margins and chewing beside the title. Set them to still or off at the top of the page; they also keep still if your device asks for reduced motion.

A **mood** menu (Lounge classic, Hotel lobby, Lift music, Sunset bossa, Rainy café, Sad lounge, Spooky, Floaty, Bright and simple, Space lounge, The long tour) sets the chords without needing any music theory. The controls are grouped into the muzak, the noise, mixing the two, the singer and your voice sample. The muzak and the noise each have an On/Off switch (`muzak(0)`, `noiseon(0)`), so you can play either one on its own, with or without voices. Every function also has a visible control (slider or menu) beside the code; moving one rewrites its line of code. Earlier versions are kept as [`v1.html`](v1.html) to [`v8.html`](v8.html).

## Example mixes

Rendered with `examples.py`:

| File | What happens |
|---|---|
| [`01-muzak.mp3`](examples/01-muzak.mp3) | The muzak on its own: FM electric piano chords, bossa bass, vibraphone and shaker |
| [`02-overlay.mp3`](examples/02-overlay.mp3) | Harsh noise laid over the top |
| [`03-spliced.mp3`](examples/03-spliced.mp3) | Muzak and noise alternate in bars, then half bars, quarters and eighths |
| [`04-swallowed.mp3`](examples/04-swallowed.mp3) | The noise slowly swallows the muzak |
| [`05-bursts.mp3`](examples/05-bursts.mp3) | Noise bursts on the beat grid, ducking the muzak |
| [`06-crushed.mp3`](examples/06-crushed.mp3) | The muzak bitcrushed a little more every two bars |

## Files

- `muzak.py`: the muzak generator (numpy)
- `noise.py`: noise generators: harsh filtered and ring-modulated noise, gated bursts, bitcrushing
- `examples.py`: renders the example mixes to `examples/` (needs numpy and ffmpeg)
- `index.html`: the live-coding page

```
python3 examples.py
```

## Licence

MIT, Sam.T.Rees. All the sounds are synthesised in code, with no samples.
