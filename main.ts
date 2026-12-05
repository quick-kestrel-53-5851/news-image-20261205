// Entry program for make.fun news-image-20261205.
// Copies the pre-drawn front page (entry.png, a JPEG) to the output dir
// and validates it first: JPEG magic bytes, 1024x1024, at most 1 MiB.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const dest = join(outDir, "entry.png");

const bytes = readFileSync(src);
if (bytes.length === 0 || bytes.length > 1048576) {
  throw new Error(`entry.png must be non-empty and at most 1 MiB, got ${bytes.length} bytes`);
}
if (bytes[0] !== 0xff || bytes[1] !== 0xd8 || bytes[2] !== 0xff) {
  throw new Error("entry.png is not a JPEG (missing FFD8FF magic)");
}
if (bytes[bytes.length - 2] !== 0xff || bytes[bytes.length - 1] !== 0xd9) {
  throw new Error("entry.png is not a whole JPEG (missing FFD9 end marker)");
}

// Parse the JPEG frame header (SOF0/SOF2) to confirm 1024x1024.
function jpegDimensions(buf: Buffer): { width: number; height: number } {
  let i = 2;
  while (i + 9 < buf.length) {
    if (buf[i] !== 0xff) throw new Error("corrupt JPEG marker stream");
    const marker = buf[i + 1];
    const len = buf.readUInt16BE(i + 2);
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { height: buf.readUInt16BE(i + 5), width: buf.readUInt16BE(i + 7) };
    }
    i += 2 + len;
  }
  throw new Error("no JPEG frame header found");
}
const dims = jpegDimensions(bytes);
if (dims.width !== 1024 || dims.height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${dims.width}x${dims.height}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

const written = statSync(dest);
if (written.size !== bytes.length) {
  throw new Error(`copy mismatch: wrote ${written.size} of ${bytes.length} bytes`);
}
console.log(`wrote ${dest} (${written.size} bytes)`);
