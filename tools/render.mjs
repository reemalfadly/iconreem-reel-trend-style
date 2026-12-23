#!/usr/bin/env node
// Deterministic reel renderer.
//   node render.mjs <reel-folder> [--check 1,4,8] [--voice narration.mp3] [--delay 0.3]
// <reel-folder>/scene.html defines: window.ready (Promise), window.DUR (seconds),
// window.seek(t) (draws the moment t from scratch), window.SFX ([{ t, type }]).
// Needs: Node 18+, `npm i puppeteer`, ffmpeg on PATH, Python 3 with numpy.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const dir = path.resolve(args[0] && !args[0].startsWith('--') ? args[0] : '.');
const opt = (name, fallback) => { const i = args.indexOf(name); return i > -1 ? args[i + 1] : fallback; };
const check = opt('--check');
const voice = opt('--voice');
const delay = Math.round(Number(opt('--delay', 0.3)) * 1000);
const FPS = 30;

// puppeteer (bundles its own Chrome) or puppeteer-core with the installed Chrome,
// looked up from the reel folder first so `npm i puppeteer` there is enough.
const load = async (name) => {
  for (const base of [dir, process.cwd()]) {
    try {
      const req = createRequire(path.join(base, 'package.json'));
      const mod = await import(pathToFileURL(req.resolve(name)).href);
      return mod.default?.default ?? mod.default ?? mod;
    } catch {}
  }
  const mod = await import(name);
  return mod.default ?? mod;
};
let puppeteer;
let executablePath = process.env.CHROME_PATH || undefined;
try {
  puppeteer = await load('puppeteer');
} catch {
  puppeteer = await load('puppeteer-core');
  executablePath ||= {
    win32: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    darwin: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  }[process.platform] || '/usr/bin/google-chrome';
}
const browser = await puppeteer.launch({
  headless: true,
  executablePath,
  args: ['--allow-file-access-from-files', '--force-color-profile=srgb', '--hide-scrollbars'],
});
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920 });
page.on('pageerror', (e) => console.error('PAGE ERROR:', e.message));
await page.goto(pathToFileURL(path.join(dir, 'scene.html')).href, { waitUntil: 'networkidle0' });
await page.evaluate(() => window.ready);
const dur = await page.evaluate(() => window.DUR);

const out = path.join(dir, check ? 'check' : 'frames');
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out);
const shoot = async (t, file) => {
  await page.evaluate((x) => window.seek(x), t);
  await page.screenshot({ path: file, type: 'jpeg', quality: 93 });
};

if (check) {
  let i = 0;
  for (const t of check.split(',').map(Number)) await shoot(t, path.join(out, `${String(i++).padStart(2, '0')}.jpg`));
  await browser.close();
  console.log(`checked ${i} frames in ${out}`);
  process.exit(0);
}

const total = Math.round(dur * FPS);
for (let f = 0; f < total; f++) await shoot(f / FPS, path.join(out, `${String(f).padStart(5, '0')}.jpg`));
fs.writeFileSync(path.join(dir, 'sfx.json'), JSON.stringify(await page.evaluate(() => window.SFX || [])));
await browser.close();

const run = (cmd, argv) => {
  const r = spawnSync(cmd, argv, { stdio: 'inherit' });
  if (r.status !== 0) { console.error(`${cmd} failed`); process.exit(1); }
};
run(process.env.PYTHON || 'python', [path.join(HERE, 'sfx.py'), dir, String(dur)]);

const audio = voice
  ? ['-i', path.join(dir, 'sfx.wav'), '-i', path.resolve(voice), '-filter_complex',
     `[2:a]aresample=48000,adelay=${delay}:all=1,apad[v];[1:a]volume=-3dB[s];[v][s]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]`,
     '-map', '0:v', '-map', '[a]']
  : ['-i', path.join(dir, 'sfx.wav'), '-af', 'volume=4dB'];

run('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(out, '%05d.jpg'), ...audio,
  '-vf', 'scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high',
  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', String(dur), '-movflags', '+faststart',
  path.join(dir, 'reel.mp4')]);
console.log(path.join(dir, 'reel.mp4'));
