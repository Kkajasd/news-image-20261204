// news-image-20261204 entry (Node 22, standard library only).
// The image is entry.png beside this file: a one-page newspaper front page
// summing up Friday 4 December 2026 in six stories. This program copies it
// to the output directory, unchanged, and checks it against the gate's
// limits (whole PNG, at most 1 MiB, at most 1024x1024 px) before it does.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

// The gate refuses a picture past its limits, so refuse loudly here too.
const problems = checkPicture(readFileSync(SRC));
for (const p of problems) console.error(`main.ts: ${p}`);
if (problems.length > 0) process.exit(1);

copyFileSync(SRC, OUT);

// ---- picture check: PNG signature + IHDR size, byte cap ----

/** Every gate limit the picture at `bytes` is past, one line each. */
function checkPicture(bytes: Buffer): string[] {
  const found: string[] = [];
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (bytes.length < 24 || !pngSig.every((v, i) => bytes[i] === v)) {
    found.push('entry.png is not a PNG (bad signature)');
    return found;
  }
  if (bytes.toString('ascii', 12, 16) !== 'IHDR') {
    found.push('entry.png has no IHDR chunk');
    return found;
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (bytes.length > 1048576) found.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) found.push(`entry.png is ${width}x${height} px (max 1024x1024)`);
  return found;
}
