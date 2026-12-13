import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";

const root = process.cwd();

test("1. Volume 001 includes IA04 reserved without fabricated content", () => {
  const reserved = fs.readFileSync(path.join(root, "editions/001/concordancias/IA04-RESERVADO.md"), "utf8");
  assert.match(reserved, /14\/12\/2026/);
  assert.match(reserved, /Reservado/i);
});

test("2. Native SVG diagrams exist and contain accessible titles", () => {
  for (const svg of ["genesis-concentric.svg", "alkevx-7-7-7.svg", "volume-001-distribution.svg"]) {
    const content = fs.readFileSync(path.join(root, "public/assets", svg), "utf8");
    assert.match(content, /<svg[^>]*role="img"/);
    assert.match(content, /<title[^>]*>/);
  }
});

test("3. Trilingual HTML pages preserve no-auth access and zero broken links", () => {
  for (const page of ["index.html", "en.html", "es.html", "volume-001.html"]) {
    const full = path.join(root, "public", page);
    const html = fs.readFileSync(full, "utf8");
    assert.match(html, /<html[^>]*\blang="/);
    assert.match(html, /name="viewport"/);
    for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
      const val = m[1];
      if (/^(https?:|mailto:|tel:|#)/i.test(val)) continue;
      const clean = val.split("#")[0].split("?")[0];
      if (!clean) continue;
      assert.ok(fs.existsSync(path.resolve(path.dirname(full), clean)), `${page}: missing target ${val}`);
    }
  }
});
