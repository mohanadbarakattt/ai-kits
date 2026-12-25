# Explainer video kit

Turns a topic into a short animated video that is drawn with code, so there is no filming and no video credits.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: draw-scenes

*Use to draw an animated video with code in a web page and turn it into an MP4 on your own computer, with no video generator.*

## Draw the scenes

Each picture is drawn from the time alone. That makes every frame repeatable, so you can check any second and change one scene without touching the rest.

1. Make `film.html` with one canvas and `window.film`:

```html
<!doctype html><meta charset="utf-8"><canvas width="1080" height="1920"></canvas>
<script>
const g = document.querySelector('canvas').getContext('2d'), W = 1080, H = 1920
const clamp = x => Math.max(0, Math.min(1, x))
const ease = (t, from, len) => 1 - (1 - clamp((t - from) / len)) ** 3
const chance = i => { const x = Math.sin(i * 127.1) * 43758.5; return x - Math.floor(x) }
const scenes = [
  { length: 2.5, draw(t, d) {
    g.fillStyle = '#131a2b'; g.fillRect(0, 0, W, H)
    const zoom = 1 + 0.08 * t / d
    g.save(); g.translate(W / 2, H / 2); g.scale(zoom, zoom)
    g.fillStyle = '#ffb71b'; g.beginPath(); g.arc(0, 0, 220 * ease(t, 0, 0.4), 0, 7); g.fill()
    g.restore()
  } },
]
window.film = { fps: 30, seconds: scenes.reduce((n, s) => n + s.length, 0), draw(t) {
  let from = 0, s = scenes[0]
  for (const x of scenes) { s = x; if (t < from + x.length) break; from += x.length }
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; s.draw(Math.min(t - from, s.length), s.length)
} }
</script>
```

2. Save this as `film.mjs`, run `npm install playwright-core` once, then `node film.mjs film.html out.mp4` or `node film.mjs film.html out.mp4 voice.wav`:

```js
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { chromium } from 'playwright-core'

const [html, out, voice] = process.argv.slice(2)
const browser = await chromium.launch({ channel: process.platform === 'win32' ? 'msedge' : 'chrome' })
const page = await browser.newPage()
page.on('pageerror', e => console.error('Drawing error:', e.message))
await page.goto(pathToFileURL(resolve(html)).href)
await page.evaluate(() => document.fonts.ready)
const { fps, seconds } = await page.evaluate(() => ({ fps: film.fps, seconds: film.seconds }))
const sound = voice ? ['-i', voice, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k'] : []
const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(fps), '-i', '-', ...sound,
  '-vf', 'scale=out_range=tv,format=yuv420p', '-t', String(seconds), '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] })
const done = once(ff, 'close')
for (let i = 0; i < Math.round(seconds * fps); i++) {
  const jpg = await page.evaluate(t => { film.draw(t); return document.querySelector('canvas').toDataURL('image/jpeg', 0.95).split(',')[1] }, i / fps)
  if (!ff.stdin.write(Buffer.from(jpg, 'base64'))) await once(ff.stdin, 'drain')
}
ff.stdin.end()
const [code] = await done
await browser.close()
process.exit(code)
```

3. Make a sheet of stills and look at it: `ffmpeg -y -i out.mp4 -vf "fps=2,scale=216:-1,tile=6x5" -frames:v 1 sheet.jpg`. That covers 15 seconds. Lower `fps` for a longer video.
4. Fix, then check with `review-animation`.

### Drawing that holds up
- Use only `t`. No clock, no `Math.random`, no CSS animation. For chance use `chance(i)`.
- Build from big shapes to small: the body, its parts, a few marks. Put something in front, the subject, then something behind.
- The most important scenes, usually the opening and the turn, deserve their own drawing. Do not repeat a light bulb.
- Neighbouring scenes must differ in place, size or subject: wide, close, inside, from above.
- Choose one style, one or two fonts and one accent colour. The accent marks what the sentence is about, and nothing else.
- In a tall video keep the subject between 20% and 70% of the height. Apps put their own buttons at the bottom and right.
- Draw words last, after resetting the camera, so they stay sharp and still.
- Use fonts, pictures and libraries whose licence allows the use, and keep a note of each.

---

# Skill: move-with-meaning

*Use to time animation, camera moves, impacts and on-screen text so they help the story, in drawn videos, motion graphics or titles.*

## Move with meaning

These are starting values. Change them when the picture asks for it.

| Thing | Start with |
|---|---|
| Something arrives | 0.3 to 0.5 s, goes 5 to 15% too far, settles |
| Something leaves | 0.15 to 0.45 s |
| Parts of one picture | 0.05 to 0.15 s apart, in reading order |
| Camera | a slow push from 100% to 108-115% over the scene |
| Glide to a new view | 0.6 to 1.2 s |
| Typed text | 16 to 22 letters a second |
| Mouse arrow to a button | 0.3 to 0.6 s |
| New picture | every 2 to 5 s, rarely more than 8 |
| A title | one second, plus a third of a second for each word |

- Land the picture on the spoken word, or just before it. Never after.
- Move the camera or the subject, rarely both.
- Cut when place or size changes a lot. Glide when it changes a little.
- Keep one thing in the same spot across a cut: the ball becomes the moon. The eye follows without help.
- Most changes are small, two or three are large, one is the largest. If all are large, none is.
- After the biggest moment, hold for half a second.
- Living things never stand fully still. They breathe, blink, and hair and clothes follow late.

### A hit that feels strong
On one frame: a sharp sound, and the target turns white for 3 or 4 frames. Then sparks fly away from the blow, the target is pushed back and returns, the camera shakes for a few frames and everything stops for about a tenth of a second.

### Text
- Captions: two to four words at a time, with the key word in the accent colour.
- A title says something the voice does not. Six words or fewer.
- Labels sit beside the thing with a line to it, never on a face.
- Arabic: whole words only, never letter by letter, no spacing between letters, and lists and arrows run right to left.

More than three flashes in any second can trigger seizures. Do not do it.

---

# Skill: review-animation

*Use before calling an animated or explainer video finished. Checks story, picture, movement and text, and says what to fix first.*

## Review the animation

Look at a sheet of stills from the whole video, and at the script with its times. Mark each finding FIX (almost surely wrong) or LOOK (may be right). Never call it ready while a FIX is open.

**Story**
- Does something move, and does the voice start, in the first second? Is there a greeting? FIX.
- Is every question it raises answered? If not, FIX.
- Is there one request at the end, or none? More than one, LOOK.
- Does the last picture stay for about two seconds, or loop cleanly?

**Picture**
- Cover the title with your hand. Can you still tell what is happening?
- Take the first still, three from the middle and the last. Do they differ in size, fullness and place?
- Two neighbours with the same picture, or a scene over 8 seconds: FIX.
- More than a third of the scenes are only words: FIX.
- Does anything stand still for a full second without a reason?
- Does any pose or shape look like something it is not?

**Text**
- Off the edge, under the captions, on a face, on top of other text: FIX.
- Too quick to read twice, or repeats what the captions say: LOOK.
- Under the buttons that the app draws: LOOK.

**Truth**
- Does each number have a source? Could anything be read as a real review, quote or customer that is not?

Change one big thing, render and look again. Ten small changes at once teach you nothing. Stop after three rounds. Then tell the person what is good, what is still weak, and which seconds need their ears and eyes, because you cannot judge sound or the feel of movement from stills.

---

# Skill: voice-and-sound

*Use to choose or record a voice, time pictures to its words, and add sound effects and music to an explainer or animated video.*

## Voice and sound

1. **Settle the script first.** Changing a word later moves every picture after it.
2. **Get the voice.** Best: the person's own recording, one file for each scene. Otherwise use a text-to-speech tool they already have. Check that its licence allows the use, never copy a real person's voice without permission, and say the voice is made by AI where the platform asks.
3. **Measure, do not guess.** Get the length of each file: `ffprobe -v error -show_entries format=duration -of csv=p=0 scene1.wav`. The scene lasts that long plus a short breath of 0.15 to 0.3 seconds.
4. **Find the key words.** Use a speech tool that gives a time for each word. Then start the move on that time.
5. **Check the times.** Speech models can stretch a word across a pause or place it early. Where words sit in silence, move them to the nearest sound. Test on the person's real recording, because a clean computer voice hides this problem.
6. **Join the scenes** into one voice file before you render, with the same sample rate and with the breaths included.

### Make a voice sound alive
It is mostly the writing. Mix short and long sentences, use contractions, put the important word last, and pause after a surprise. Write hard names the way they sound. To go faster, cut words. Do not speed up the voice.

### Sounds
- Three to five in a short video, on things people can see happen. The real sound of the thing beats a whoosh.
- Put them exactly on the hit. A riser ends on the reveal. Half a second of silence before a big moment is stronger than more volume.
- Nothing under a quiet or serious line.

### Music
One track, chosen by mood, well under the voice and quieter while someone speaks. None under grief, scripture or the pause in a joke. Keep a note of the licence for every track and sound.

You cannot hear the result. You can measure loudness, peaks and silence, so say what you measured and ask the person to listen.

---

# Skill: write-explainer

*Use first when making an explainer or animated video. Turns a topic into checked facts, three openings, a story shape and a script with one picture for each sentence.*

## Write the explainer

1. **Know the viewer.** Who is it for, where will it be posted, in which language? Ask at most two questions. They are bored or busy, not students.
2. **Collect facts.** Keep a source for every number and give the list to the person. Not sure means it stays out.
3. **Write three openings** that differ in idea, not in wording. Recommend one and say why in a line. All must be true:
   - the strange fact, whole, in one sentence
   - the result first, then how it came to be
   - something the viewer did this week
   - the wrong belief, said with confidence, then knocked down
4. **Choose one shape:**

| Shape | Order |
|---|---|
| Why does it happen | Strange fact, what people think, what really happens, proof, use it tonight |
| Rabbit hole | A thing they touched today, then three answers that each raise a stranger question, then back to the thing |
| Myth | The belief, why it seems right, the turn, the truth, what to do instead |
| Journey | Follow one object through the system, from start to end |
| Compare | Two things side by side, one test, the surprise, which to choose |

5. **Write only the words first.** Read them once as if you were bored and once at speaking speed. Cut every sentence nobody would miss. About 2 to 2.4 words a second, so 30 seconds is 60 to 72 words.
6. **Open a question early and answer it late.** Raise the next one just before you answer the last. Every question you raise gets an answer.
7. **Join sentences with "but", "so" or "which means".** If you need "also", you went sideways.
8. **End on the answer,** with one request that fits the topic, or a last line that leads back into the first.
9. **Now give each sentence a picture** in a table: sentence, key word, what is seen, what changes. Use the noun or the verb of that sentence.

### Tests before drawing
- **Swap test:** put another topic's title on it. If the pictures still fit, they are too general.
- **Silent test:** say what changes in each scene with one verb. It melts, it opens, it falls behind. "Appears" means the scene does nothing yet.

### Rules
- No greeting, no "in this video", no "did you know".
- No invented quotes, reviews, numbers or people.
- Do not frighten people about health, money, their body or children to keep them watching.
- Learn from another channel's method. Never copy its characters, artwork or shots.
- Write Arabic, or any other language, from the start in that language and ask which dialect. A translated script sounds translated.
- Quote scripture only from text the person gives or confirms, whole and with its reference.
