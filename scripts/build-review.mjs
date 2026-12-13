import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const dist = path.join(root, "dist");

function copyRecursive(src, dst) {
  const st = fs.statSync(src);
  if (st.isDirectory()) {
    fs.mkdirSync(dst, { recursive: true });
    for (const entry of fs.readdirSync(src)) {
      copyRecursive(path.join(src, entry), path.join(dst, entry));
    }
    return;
  }
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
}

fs.rmSync(dist, { recursive: true, force: true });
fs.mkdirSync(dist, { recursive: true });

copyRecursive(path.join(root, "public"), path.join(dist, "public"));
copyRecursive(path.join(root, "editions"), path.join(dist, "editions"));

for (const fn of ["README.md", "EDITORIAL.md", "FOUNDATION.md", "AUDITORIA-IA01.md", "MANIFEST-SHA256.txt"]) {
  const src = path.join(root, fn);
  if (fs.existsSync(src)) {
    fs.copyFileSync(src, path.join(dist, fn));
  }
}

// Validate HTML files in dist/public
const htmlFiles = fs.readdirSync(path.join(dist, "public")).filter((f) => f.endsWith(".html"));
const errors = [];
for (const fn of htmlFiles) {
  const full = path.join(dist, "public", fn);
  const html = fs.readFileSync(full, "utf8");
  if (!/<html[^>]*\blang=["'][^"']+["']/i.test(html)) errors.push(`${fn}: missing lang`);
  if (!/<title>[^<]+<\/title>/i.test(html)) errors.push(`${fn}: missing title`);
  if (!/<meta[^>]*name=["']viewport["']/i.test(html)) errors.push(`${fn}: missing viewport`);
  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    const val = m[1];
    if (/^(https?:|mailto:|tel:|#|data:)/i.test(val)) continue;
    const clean = val.split("#")[0].split("?")[0];
    if (!clean) continue;
    const target = path.resolve(path.dirname(full), clean);
    if (!fs.existsSync(target)) {
      errors.push(`${fn}: broken link ${val}`);
    }
  }
}

if (errors.length > 0) {
  throw new Error(`Review build verification failed:\n${errors.join("\n")}`);
}

const manifest = {
  htmlFiles: htmlFiles.length,
  sha256: crypto
    .createHash("sha256")
    .update(htmlFiles.sort().map((f) => fs.readFileSync(path.join(dist, "public", f))).reduce((a, b) => Buffer.concat([a, b]), Buffer.alloc(0)))
    .digest("hex"),
};
fs.writeFileSync(path.join(dist, "build-manifest.json"), JSON.stringify(manifest, null, 2) + "\n");
console.log(`Built ALKEVX-Global-Review dist/ cleanly (${manifest.htmlFiles} HTML pages, sha256=${manifest.sha256})`);
