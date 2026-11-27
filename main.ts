import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const src = join(root, "entry.png");
const outDir = "/output";
const out = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length > 1024 * 1024) {
  console.error(`error: entry.png is ${buf.length} bytes, over the 1 MiB limit`);
  process.exit(1);
}
if (buf.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  console.error("error: entry.png is not a PNG file");
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  console.error(`error: entry.png is ${width}x${height}, expected 1024x1024`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, out);
console.log(`wrote ${out} (${width}x${height}, ${buf.length} bytes)`);
