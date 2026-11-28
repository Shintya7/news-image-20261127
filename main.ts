// Friday's World — news-image-20261127 (Node 22, standard library only).
// The entry image is the prebuilt entry.png beside this file; the program
// validates it and copies it to /output/entry.png, deterministically.
// It never runs draw.py, never spawns a subprocess, never uses the network.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const bytes = readFileSync(src);

// Validate: PNG signature + IHDR 1024x1024, so a corrupt image fails loudly.
// The first chunk must be a 13-byte IHDR before trusting the width/height
// fields at offsets 16/20.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 33 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('entry.png is not a PNG file');
}
if (bytes.readUInt32BE(8) !== 13 || !bytes.subarray(12, 16).equals(Buffer.from('IHDR'))) {
  throw new Error('entry.png first chunk must be a 13-byte IHDR');
}
if (bytes.readUInt32BE(16) !== 1024 || bytes.readUInt32BE(20) !== 1024) {
  throw new Error('entry.png must be 1024x1024');
}
if (bytes.length > 1048576) {
  throw new Error('entry.png must be at most 1 MiB');
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
