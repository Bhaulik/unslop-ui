#!/usr/bin/env node
import { mkdir, readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";

const root = join(fileURLToPath(new URL(".", import.meta.url)), "..");
const out = join(root, "video", "assets", "mobile");

// The video phone bleeds off the bottom of the frame, so stills only need the top.
const STILL_HEIGHT = 690;

const examples = [
  "01-left-borders",
  "02-glows-gradients",
  "03-emoji-icons",
  "04-nested-modals",
  "05-badges",
  "06-live-dots",
  "07-eyebrows",
  "08-study-apps",
  "09-invented-numbers",
  "10-reuse-components",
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
  return new Promise((resolve) => server.listen(0, "127.0.0.1", () => resolve(server)));
}

const server = await serve();
const { port } = server.address();
await mkdir(out, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width: 390, height: 844 },
  deviceScaleFactor: 3,
});

for (const name of examples) {
  for (const state of ["before", "after"]) {
    await page.goto(`http://127.0.0.1:${port}/examples/mobile/${name}.html?state=${state}`, {
      waitUntil: "networkidle",
    });
    await page.evaluate(() => { document.body.dataset.crop = "1"; });
    await page.screenshot({
      path: join(out, `${name}-${state}.png`),
      clip: { x: 0, y: 0, width: 390, height: STILL_HEIGHT },
    });
  }
}

await browser.close();
server.close();
console.log(`wrote ${examples.length * 2} mobile stills to ${out}`);
