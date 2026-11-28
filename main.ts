// "The World Today" — Saturday 28 November 2026.
// Copies the pre-rendered front page (entry.png, drawn by
// tools/make-image.py) to the output directory the grader provides.
// Node 22, standard library only; no network, no clock, no randomness.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(resolve(outDir), "entry.png");

const data = readFileSync(source);
if (data.length < 8 || data[0] !== 0x89 || data[1] !== 0x50 || data[2] !== 0x4e ||
    data[3] !== 0x47 || data[4] !== 0x0d || data[5] !== 0x0a || data[6] !== 0x1a ||
    data[7] !== 0x0a) {
  throw new Error("entry.png is not a PNG file");
}
if (data.length > 1048576) {
  throw new Error(`entry.png is ${data.length} bytes, over the 1 MiB limit`);
}
// Parse the IHDR chunk: bytes 16-19 are width, 20-23 are height (big-endian).
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (!existsSync(outDir)) {
  mkdirSync(outDir, { recursive: true });
}
copyFileSync(source, target);
const written = statSync(target);
if (written.size !== data.length) {
  throw new Error("output size does not match entry.png");
}
console.log(`wrote ${target} (${written.size} bytes)`);
