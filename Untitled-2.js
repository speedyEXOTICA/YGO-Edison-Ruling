import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const exts = new Set(['.html', '.js', '.mjs', '.ts', '.css']);
const skipDirs = new Set(['node_modules', '.git', 'dist', 'build']);

const files = [];
function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (skipDirs.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full);
    else if (exts.has(path.extname(entry.name))) files.push(full);
  }
}
walk(root);

const patterns = [
  /de&en|de-en|bilingual/i,
  /data-i18n[a-z-]*/i,
  /filter.?ansicht|ansicht|placeholder/i,
  /localStorage\.(get|set)Item\(['"]([^'"]*(lang|i18n|locale)[^'"]*)['"]/i,
];

for (const file of files) {
  const lines = fs.readFileSync(file, 'utf8').split(/\r?\n/);
  const hits = [];
  lines.forEach((line, idx) => {
    if (patterns.some((re) => re.test(line))) {
      hits.push(`${idx + 1}: ${line.trim().slice(0, 140)}`);
    }
  });
  if (hits.length) {
    console.log(`\n=== ${path.relative(root, file)} ===`);
    console.log(hits.slice(0, 25).join('\n'));
  }
}
