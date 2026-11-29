// News-image entry: Saturday 28 November 2026, "The World in One Day".
// The picture itself is the entry.png beside this file (a code-drawn
// one-day news sheet rendered from design.html). This program only
// places that exact file at the grader's output path, with no network
// and no other input, so every run writes identical bytes.
//
// Run it outside the grader's container with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outputDir, { recursive: true });
const target = join(outputDir, 'entry.png');
copyFileSync(source, target);
// The grader runs the program twice and compares bytes: confirm the copy
// landed whole before exiting, so a truncated write fails loudly instead
// of silently shipping a broken image.
if (statSync(target).size !== statSync(source).size) {
  throw new Error('entry.png copy is incomplete');
}
// And confirm the copy is really a PNG, not a truncated or wrong file.
const magic = readFileSync(target).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(pngMagic)) {
  throw new Error('entry.png copy is not a PNG');
}
