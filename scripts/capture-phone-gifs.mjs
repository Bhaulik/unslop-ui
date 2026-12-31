#!/usr/bin/env node
// Before and after GIFs for the phone-only examples (m01 to m18). Needs ffmpeg and Google Chrome.
import { execFileSync } from "node:child_process";
import { mkdtempSync, readdirSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { chromium } from "playwright";

const root = join(fileURLToPath(new URL(".", import.meta.url)), "..");
const dir = join(root, "examples", "mobile");
const tmp = mkdtempSync(join(tmpdir(), "phone-gifs-"));
const browser = await chromium.launch({ channel: "chrome" });
const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });

for (const file of readdirSync(dir).filter((f) => /^m\d\d-.*\.html$/.test(f))) {
  const name = file.replace(".html", "");
  for (const state of ["before", "after"]) {
    await page.goto(`${pathToFileURL(join(dir, file))}?state=${state}`);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: join(tmp, `${state}.png`) });
  }
  // One frame per state: red border for before, green for after.
  execFileSync("ffmpeg", ["-y", "-loglevel", "error",
    "-loop", "1", "-t", "1.6", "-i", join(tmp, "before.png"), "-loop", "1", "-t", "2.4", "-i", join(tmp, "after.png"),
    "-filter_complex",
    "[0]fps=10,scale=320:-2:flags=lanczos,setsar=1,pad=iw+8:ih+8:4:4:0xb42318[a];[1]fps=10,scale=320:-2:flags=lanczos,setsar=1,pad=iw+8:ih+8:4:4:0x177245[b];[a][b]concat=n=2:v=1,split[x][y];[x]palettegen=max_colors=96[p];[y][p]paletteuse=dither=none",
    join(root, "media", `${name}.gif`)]);
}
await browser.close();
rmSync(tmp, { recursive: true });
