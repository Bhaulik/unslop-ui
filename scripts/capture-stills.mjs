#!/usr/bin/env node
import { mkdir } from "node:fs/promises";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";

const root = join(fileURLToPath(new URL(".", import.meta.url)), "..");
const out = join(root, "video", "assets", "screens");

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

const server = await serve();
const { port } = server.address();
await mkdir(out, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width: 960, height: 640 },
  deviceScaleFactor: 2,
});

for (const name of examples) {
  for (const state of ["before", "after"]) {
    await page.goto(`http://127.0.0.1:${port}/examples/${name}.html?state=${state}&chrome=0`, {
      waitUntil: "networkidle",
    });
    await page.locator(".stage").screenshot({
      path: join(out, `${name}-${state}.png`),
    });
  }
}

await browser.close();
server.close();
console.log(`wrote ${examples.length * 2} stills to ${out}`);
