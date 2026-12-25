---
name: draw-scenes
description: Use to draw an animated video with code in a web page and turn it into an MP4 on your own computer, with no video generator.
---

# Draw the scenes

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

## Drawing that holds up
- Use only `t`. No clock, no `Math.random`, no CSS animation. For chance use `chance(i)`.
- Build from big shapes to small: the body, its parts, a few marks. Put something in front, the subject, then something behind.
- The most important scenes, usually the opening and the turn, deserve their own drawing. Do not repeat a light bulb.
- Neighbouring scenes must differ in place, size or subject: wide, close, inside, from above.
- Choose one style, one or two fonts and one accent colour. The accent marks what the sentence is about, and nothing else.
- In a tall video keep the subject between 20% and 70% of the height. Apps put their own buttons at the bottom and right.
- Draw words last, after resetting the camera, so they stay sharp and still.
- Use fonts, pictures and libraries whose licence allows the use, and keep a note of each.
