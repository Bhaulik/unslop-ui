#!/usr/bin/env node
import { spawn } from "node:child_process";
import { mkdir, rm } from "node:fs/promises";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";

const root = join(fileURLToPath(new URL(".", import.meta.url)), "..");
const media = join(root, "media");
const tmp = join(root, "tmp", "frames");

const examples = [
  "01-left-borders",
  "02-extra-text",
  "03-nested-modals",
  "04-plain-copy",
  "05-critique-delete",
  "06-badges",
  "07-layout-shift",
  "08-full-row",
  "09-study-apps",
  "10-one-skeleton",
  "11-glows-gradients",
  "12-emoji-icons",
  "13-live-dots",
  "14-eyebrows",
  "15-scrollbar",
  "16-button-labels",
  "17-font-sizes",
  "18-unusual-chars",
  "19-invented-numbers",
  "20-reuse-components",
];

const mime = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".woff2": "font/woff2",
};

function serve() {
  const server = createServer(async (req, res) => {
    const url = new URL(req.url, "http://127.0.0.1");
    const path = join(root, decodeURIComponent(url.pathname));
    try {
      const body = await readFile(path);
      res.writeHead(200, { "content-type": mime[extname(path)] || "application/octet-stream" });
      res.end(body);
    } catch {
      res.writeHead(404);
      res.end("not found");
    }
  });
  return new Promise((resolve) => {
    server.listen(0, "127.0.0.1", () => resolve(server));
  });
}

function run(cmd, args) {
  return new Promise((resolve, reject) => {
    const child = spawn(cmd, args, { stdio: "inherit" });
    child.on("exit", (code) => (code === 0 ? resolve() : reject(new Error(`${cmd} ${code}`))));
  });
}

const server = await serve();
const { port } = server.address();
await mkdir(media, { recursive: true });
await rm(tmp, { recursive: true, force: true });
await mkdir(tmp, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 960, height: 640 }, deviceScaleFactor: 1 });

for (const name of examples) {
  const dir = join(tmp, name);
  await mkdir(dir, { recursive: true });
  const shots = [
    ["before", 0],
    ["before", 1],
    ["before", 2],
    ["before", 3],
  ];
  await page.goto(`http://127.0.0.1:${port}/examples/${name}.html?state=before&chrome=0`);
  await page.waitForTimeout(150);
  for (const [, i] of shots) {
    await page.screenshot({ path: join(dir, `f${String(i).padStart(2, "0")}.png`) });
  }
  for (let i = 0; i <= 10; i++) {
    const t = i / 10;
    await page.evaluate((p) => {
      const after = document.querySelector(".pane.after");
      after.style.clipPath = `inset(0 0 0 ${(1 - p) * 100}%)`;
    }, t);
    await page.screenshot({ path: join(dir, `f${String(i + 4).padStart(2, "0")}.png`) });
  }
  await page.goto(`http://127.0.0.1:${port}/examples/${name}.html?state=after&chrome=0`);
  await page.waitForTimeout(80);
  for (let i = 15; i <= 20; i++) {
    await page.screenshot({ path: join(dir, `f${String(i).padStart(2, "0")}.png`) });
  }
  const gif = join(media, `${name}.gif`);
  await run("ffmpeg", [
    "-y",
    "-framerate",
    "8",
    "-i",
    join(dir, "f%02d.png"),
    "-vf",
    "scale=800:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer",
    gif,
  ]);
  console.log("wrote", gif);
}

await browser.close();
server.close();
