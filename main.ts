// news-image-20261205: "THE WORLD IN ONE DAY" — a dense illustrated front page
// summing up Saturday 5 December 2026. The picture itself is rendered at build
// time by render.py (PIL, system DejaVu fonts) and stored beside this file as
// entry.png; this program only copies those exact bytes to the output directory,
// so two runs write identical bytes and the program needs no network.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = join(HERE, "entry.png");
const DST = join(OUT_DIR, "entry.png");

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DST);

// The gate refuses a picture past its limits, so report them on stderr here
// before the grader ever sees the file: at most 1 MiB, at most 1024x1024.
const problems = pictureProblems(SRC);
for (const line of problems) console.error(line);
if (problems.length === 0) {
  const bytes = statSync(DST).size;
  console.log(`wrote ${DST} (${bytes.toLocaleString("en-US")} bytes)`);
}

/** Every gate limit the picture at `file` breaks, as plain lines (none when it is fine). */
function pictureProblems(file: string): string[] {
  const data = readFileSync(file);
  const found: string[] = [];
  const name = file.slice(file.lastIndexOf("/") + 1);
  if (data.length > 1048576) {
    found.push(`picture cap: ${name} is ${data.length.toLocaleString("en-US")} bytes (max 1,048,576)`);
  }
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = data.length >= 24 && pngSig.every((v, i) => data[i] === v);
  if (!isPng) {
    found.push(`picture: ${name} is not a PNG`);
    return found;
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    found.push(`picture cap: ${name} is ${width}x${height} pixels (max 1024x1024)`);
  }
  return found;
}
