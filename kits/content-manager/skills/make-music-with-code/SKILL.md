---
name: make-music-with-code
description: Use to make simple background music for videos with a script, so there is no sample, stock track or licence to worry about.
---

# Make background music with code

Good for beds under a voice. For a song people should notice, work with a musician.

1. **Choose the feeling, then the numbers:**

| Feeling | Speed | Scale | Sounds |
|---|---|---|---|
| Calm, thinking | 60 to 75 | major or lydian | soft pad, bell, piano |
| Warm, everyday | 78 to 100 | dorian | electric piano, soft drums |
| Happy, busy | 105 to 120 | major | plucked strings, claps |
| Tense | 65 to 90 | minor | low pad, slow drum, few notes |
| Game, chase | 140 to 150 | minor or major | square wave, fast hats |
| Middle Eastern colour | around 90 | hijaz | darbuka pattern, plucked strings |

2. **Build it in layers:** four chords that repeat, a bass on the first note of each chord, drums, then a short tune. Bring layers in every 8 bars, so it grows.
3. **Leave room for the voice.** Little between 1 and 4 kHz, light bass, no busy tune under speech.
4. **Make it human.** Move notes by a few milliseconds and change their force a little. Use a fixed seed, so the same script gives the same song.
5. **Make it loop.** Let notes and echo that pass the end come back in at the start. Listen across the join.
6. **Finish:** the same loudness for every track, peaks under -1 dB after the file is compressed, saved as 48 or 44.1 kHz stereo.
7. **Test:** measure peaks, silence and the join. Then ask a person to listen, because you cannot hear it.

Do not write "in the style of" a living artist, and do not rebuild a known tune. If you are not sure a tune is new, change it.

Ready-made: the [Video engine](https://github.com/mohanadbarakattt/video-engine/tree/main/assets/music) has 14 tracks made this way.
