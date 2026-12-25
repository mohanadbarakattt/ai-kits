# Content manager kit

Runs a small video studio on your own computer: the setup, the voice, the music and the posting, with an AI doing the legwork.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: direct-the-voice

*Use to make a voice-over sound alive, with a person or a computer voice. Gives each line a tone, a pace and a word to stress, then checks the recording.*

## Direct the voice

One tone from start to end is what makes people leave. Give each line a job, and let the tone follow the job.

| Tone | Sounds | Use it for |
|---|---|---|
| Curious | Leans in, a little higher | The first line |
| Natural | As the voice is | Most of the story |
| Serious | Lower and slower, falls at the end | The turn |
| Warm | Close and kind | The answer |
| Bright | Higher and quicker | Good news, what to do next |
| Urgent | Fast and strong | Danger, a deadline that is real |
| Calm | Slow and level | Lessons |
| Sad | Quiet and falling | Loss. Use no music under it |

1. **Mark the script.** For each line: tone, pace, one word to stress, and the pause after it. Two or three tones are enough for 30 seconds.
2. **Fix the words before the voice.** One thought in a sentence, the important word last, contractions, hard names written the way they sound.
3. **Person recording:** give them the marked script and ask for two takes of the first line and the turn. **Computer voice:** make each line by itself, then join them. Change speed by at most a tenth, and height only a little, or it sounds like a machine.
4. **Check the result against these starting points:**

| Measure | Fine | If not |
|---|---|---|
| Speed | 115 to 195 words a minute | Cut words before you speed up |
| Pauses | At least one every 9 seconds | Half a second of quiet before the answer |
| Longest pause | Under 2.2 seconds | People may think it stopped |
| Force | Some phrases stronger than others | Stress one word in each important line |

   They are rules of thumb for short videos, not laws.
5. **Let a person listen.** You can measure a voice but you cannot hear it. Name the two lines you are least sure of.

Never copy a real person's voice without their permission, and say it is a computer voice where the platform asks.

---

# Skill: drawn-presenter

*Use to make a talking, drawn host for a video from a script, on your own computer, when nobody wants to be on camera and an AI avatar service is not wanted.*

## Make a drawn presenter

1. **Script first.** An empty line starts a new section, and each section gets one picture beside the host.
2. **Voice next.** Make or record it before drawing anything, because the mouth follows it.
3. **Design one simple character:** face, hair, clothes, a few colours. Draw it in code, in layers: body, head, eyes, mouth, arms. Save the choices in a file, so the same host comes back in every video.
4. **Move the mouth with the sound.** Take the loudness of the voice for each frame, smooth it a little, and open the mouth by that much. It must close fully in pauses.
5. **Add the small things that make it alive:**
   - Blink every 2 to 6 seconds, never on a fixed beat.
   - Hands come up while talking and rest in pauses.
   - Sway a little, slowly. Look at the picture when it appears.
   - Use a fixed seed for anything random, so each export is the same.
6. **Set the frame.** Tall video: host at the bottom, picture on top. Wide video: host on one side, picture on the other. Keep captions off the face.
7. **Check stills** at a pause, a loud word and a section change. The mouth is the first thing that looks wrong.

The host is a drawing. It never says "I bought this", never gives a review and never pretends to be a customer, a doctor or a real person.

---

# Skill: make-music-with-code

*Use to make simple background music for videos with a script, so there is no sample, stock track or licence to worry about.*

## Make background music with code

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

---

# Skill: post-everywhere

*Use to publish or schedule one video on several channels, such as YouTube, TikTok, Instagram, X and LinkedIn, by hand or through a scheduling tool.*

## Post one video in many places

**You prepare. The person posts.** Save drafts where the tool has them. Post or schedule only after a clear yes to a list that shows the video, the text, the channels and the time.

1. **Check the file:** right shape, sound on, captions readable, first picture not black, last word not cut.
2. **Write the text for each channel.** Same fact, different words.

| Place | Look at |
|---|---|
| YouTube | A title of up to 100 letters. Say if it is made for children |
| TikTok | Who can see it, comments, and the label for paid or AI content |
| Instagram, Facebook | The first line has to work alone. Facebook posts go to a page |
| X | 280 letters on a free account |
| LinkedIn | Post as the person or as the company page? Ask |

   Limits change. Check the tool's own message before you blame the text.
3. **Be careful with "private".** YouTube and TikTok can hide a test post. Most others show it to everyone at once.
4. **Mark AI content** where the place asks, and paid content always.
5. **Upload once, then post to each channel by itself.** If one fails, do not repeat the ones that worked, or people see it twice.
6. **Keep keys safe.** The person pastes a key into the tool's own settings, never into the chat, a script or a repo.
7. **Report:** posted, scheduled, failed and why, with links.

Look at the numbers after a week, not after an hour. Change one thing at a time.

---

# Skill: set-up-studio

*Use to choose free tools for recording, captions, voices, animation, export and posting on your own computer, or to organise the files of video projects.*

## Set up a studio on your own computer

1. **Ask what they make and on which computer.** Install only what the next video needs.
2. **Choose from this list.** Check the licence again on the project's page before you sell anything made with it.

| Job | Tool | Watch out for |
|---|---|---|
| Cut, mix, export | [FFmpeg](https://ffmpeg.org) | Fine to use. If you ship it inside an app, use an LGPL build, since common downloads are GPL |
| Captions from speech | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT) | Models ending in `.en` know only English. Word times drift, so check them |
| Offline voices | [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) | The model's terms ban impersonation and ask you to say the voice is made by a machine |
| Run voice and caption models | [ONNX Runtime](https://github.com/microsoft/onnxruntime) (MIT) | Each model has its own licence |
| 3D pictures | [three.js](https://github.com/mrdoob/three.js) (MIT) | |
| Titles from web pages | [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0) | Slow for long videos. Render only the seconds with titles |
| Make an MP4 in the browser | [mediabunny](https://github.com/Vanilagy/mediabunny) (MPL 2.0) | Keep its files unchanged, or share your changes |
| Copy the timing of a motion | [reanimate](https://github.com/NiazMorshed2007/reanimate) (MIT) | Copy the movement, never the artwork |
| Test an app or read a page | [Playwright](https://github.com/microsoft/playwright) (Apache 2.0) | |
| Schedule posts | [Postiz](https://github.com/gitroomhq/postiz-app) (AGPL 3.0) | AGPL has duties if you change it and offer it to others |
| Sounds | [Kenney](https://kenney.nl/assets), [Freesound](https://freesound.org) | On Freesound, filter by CC0 |
| Fonts | [Google Fonts](https://fonts.google.com) | Nearly all are open. Keep the licence file |

Good reading for an AI that edits: [video-use](https://github.com/browser-use/video-use), [cinetic](https://github.com/Leonxlnx/cinetic), [cpp-motion-guide](https://github.com/cth9191/cpp-motion-guide), [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (all MIT). For Arabic: [awesome-claude-arabic](https://github.com/AmjadShakhshir/awesome-claude-arabic).

3. **Make one folder for each video:** `2026-01-15 Name`, with `01 Raw`, `02 References`, `03 B-roll`, `04 Audio`, `05 Graphics`, `06 Script`, `07 Exports`.
   - Never edit or move what is in `01 Raw`.
   - References are for looking at. Ask before one goes into an export.
   - Keep a licence note beside every stock file.
   - Keep the brand's logo, colours, fonts and characters in one shared folder.
4. **Prove it with ten seconds.** Take a short clip through every step, from recording to export, before the real one.

Give the person a list of what you installed, how big it is and how to remove it.

---

# Skill: study-a-video

*Use when someone shares a video they like and wants theirs to work the same way. Measures its cuts, pace, words, sound and colour, then turns that into a plan.*

## Study a video you like

Work from a file the person has the right to use. Copy the method. Never copy the words, artwork, characters, music or footage.

1. **Measure.** Do not trust your impression.
   - Length and size: `ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 video.mp4`
   - Cuts: `ffmpeg -hide_banner -i video.mp4 -vf "select='gt(scene,0.3)',showinfo" -an -f null -` and read each `pts_time`. Lower 0.3 if cuts are missing. Jump cuts inside one shot often stay hidden.
   - Loudness and pauses: `ffmpeg -hide_banner -i video.mp4 -af "silencedetect=n=-35dB:d=0.3,ebur128=framelog=quiet" -vn -f null -`. If the pauses are never silent, there is music or room sound.
   - Words with times, from a speech tool.
   - One picture for each shot, just after the cut.
2. **Fill this table,** one row for each shot: time, length, what is said, what is seen, what changed, why it is there.
3. **Find the pattern:**
   - What happens in the first two seconds, in picture and in words?
   - Which question opens, and when is it answered?
   - The middle shot length, and where it slows down on purpose.
   - Where text appears, how many words, for how long.
   - The two or three loudest moments, and the quiet just before them.
4. **Say what you know and what you guess.** You can see how it is made. You cannot see why it got views: the person, the topic, the timing and luck count too.
5. **Write a plan for their video:** the same jobs in the same order, with their own story, words and pictures.
6. **Compare after the first cut.** Measure the draft the same way and show both side by side: length, middle shot, first cut, pauses, brightness. Match the pace, and match colour only if the scenes are alike.
