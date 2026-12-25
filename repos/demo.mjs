// Draws the animation for each repo: node repos/demo.mjs [repo ...] [--sheet]. Called by repos.py.
// Needs FFmpeg, Edge or Chrome, and playwright-core (set PLAYWRIGHT to its folder, or npm i --no-save playwright-core).
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { mkdirSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url)), out = join(here, '../.repos');
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT || 'playwright-core');
const args = process.argv.slice(2), sheet = args.includes('--sheet'), only = args.filter((a) => !a.startsWith('--'));
const list = JSON.parse(readFileSync(join(here, 'repos.json'), 'utf8')).filter((r) => !only.length || only.includes(r.repo));
const browser = await chromium.launch({ channel: process.platform === 'win32' ? 'msedge' : 'chrome' });

async function encode(page, times, options, file) {
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'png', '-framerate', '12', '-i', '-', ...options, file], { stdio: ['pipe', 'inherit', 'inherit'] }), done = once(ff, 'close');
  for (const t of times) {
    const png = await page.evaluate((x) => { film.draw(x); return document.querySelector('canvas').toDataURL('image/png').split(',')[1]; }, t);
    if (!ff.stdin.write(Buffer.from(png, 'base64'))) await once(ff.stdin, 'drain');
  }
  ff.stdin.end(); const [code] = await done; if (code) throw new Error(`FFmpeg failed on ${file}`);
}
// In the order the README lists them, which is the order they are used.
const order = (dir) => { const text = readFileSync(join(dir, 'README.md'), 'utf8'); return readdirSync(join(dir, 'skills')).sort((a, b) => text.indexOf(`| \`${a}\``) - text.indexOf(`| \`${b}\``)); };
async function one(r) {
  const page = await browser.newPage(); page.on('pageerror', (e) => { console.error(r.repo, e.message); process.exitCode = 1; });
  await page.goto(pathToFileURL(join(here, 'demo.html')).href);
  const dir = join(out, r.repo), assets = join(dir, 'assets'); mkdirSync(assets, { recursive: true });
  const art = `data:image/webp;base64,${readFileSync(join(here, 'art', `${r.art}.webp`)).toString('base64')}`;
  const seconds = await page.evaluate((d) => start(d), { ...r, art, skills: order(dir) });
  const times = Array.from({ length: Math.round(seconds * 12) }, (_, i) => i / 12);
  if (sheet) await encode(page, [1, 3.4, 4.8, seconds - .5], ['-vf', 'scale=500:-1,tile=2x2', '-frames:v', '1'], join(here, '../.repos', `${r.repo}.png`));
  else {
    await encode(page, times, ['-vf', 'split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', '-loop', '0'], join(assets, 'demo.gif'));
  }
  await page.close();
}
for (let i = 0; i < list.length; i += 3) await Promise.all(list.slice(i, i + 3).map(one)); // three at a time
await browser.close();
