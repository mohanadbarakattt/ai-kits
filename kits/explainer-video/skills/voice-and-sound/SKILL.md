---
name: voice-and-sound
description: Use to choose or record a voice, time pictures to its words, and add sound effects and music to an explainer or animated video.
---

# Voice and sound

1. **Settle the script first.** Changing a word later moves every picture after it.
2. **Get the voice.** Best: the person's own recording, one file for each scene. Otherwise use a text-to-speech tool they already have. Check that its licence allows the use, never copy a real person's voice without permission, and say the voice is made by AI where the platform asks.
3. **Measure, do not guess.** Get the length of each file: `ffprobe -v error -show_entries format=duration -of csv=p=0 scene1.wav`. The scene lasts that long plus a short breath of 0.15 to 0.3 seconds.
4. **Find the key words.** Use a speech tool that gives a time for each word. Then start the move on that time.
5. **Check the times.** Speech models can stretch a word across a pause or place it early. Where words sit in silence, move them to the nearest sound. Test on the person's real recording, because a clean computer voice hides this problem.
6. **Join the scenes** into one voice file before you render, with the same sample rate and with the breaths included.

## Make a voice sound alive
It is mostly the writing. Mix short and long sentences, use contractions, put the important word last, and pause after a surprise. Write hard names the way they sound. To go faster, cut words. Do not speed up the voice.

## Sounds
- Three to five in a short video, on things people can see happen. The real sound of the thing beats a whoosh.
- Put them exactly on the hit. A riser ends on the reveal. Half a second of silence before a big moment is stronger than more volume.
- Nothing under a quiet or serious line.

## Music
One track, chosen by mood, well under the voice and quieter while someone speaks. None under grief, scripture or the pause in a joke. Keep a note of the licence for every track and sound.

You cannot hear the result. You can measure loudness, peaks and silence, so say what you measured and ask the person to listen.
