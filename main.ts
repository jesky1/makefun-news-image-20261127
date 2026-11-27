// The World in One Day — 27 November 2026 (make.fun: news-image-20261127)
//
// Entry point. The repository ships the finished front page as entry.png;
// this program checks that the file is exactly the image the competition
// allows and then places it at the output path the grader reads.
//
// Contract (from the competition kit):
//   - one PNG image, at most 1 MiB, at most 1024 x 1024 pixels
//   - written to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
//   - no network, standard library only, deterministic: the output bytes
//     are the shipped bytes, so two runs always agree.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576; // 1 MiB
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

const bytes = readFileSync(source);

if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
for (let i = 0; i < PNG_SIGNATURE.length; i++) {
  if (bytes[i] !== PNG_SIGNATURE[i]) fail("entry.png is not a PNG file");
}
// IHDR starts at offset 8: 4 bytes length, "IHDR", then width and height.
if (bytes.toString("ascii", 12, 16) !== "IHDR") fail("entry.png has no IHDR");
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
  fail(`entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`);
}
// A whole PNG ends with the IEND chunk: length 0, "IEND", its CRC.
// A truncated file fails here instead of reaching the judge half-written.
const tail = bytes.subarray(bytes.length - 12);
if (tail.readUInt32BE(0) !== 0 || tail.toString("ascii", 4, 8) !== "IEND") {
  fail("entry.png does not end with an IEND chunk (truncated?)");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`wrote ${target}: ${bytes.length} bytes, ${width}x${height}`);
