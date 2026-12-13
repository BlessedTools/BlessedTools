const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const readme = fs.readFileSync(path.join(root, 'README.md'), 'utf8');
const references = [...readme.matchAll(/(?:src|srcset)="(assets\/[^" ]+)"/g)].map(m => m[1]);
for (const file of references) assert(fs.existsSync(path.join(root, file)), `Missing asset ${file}`);
assert.equal(new Set([...readme.matchAll(/#project\/([a-z-]+)/g)].map(m => m[1])).size, 14);
assert(fs.readFileSync(path.join(root, 'assets/header.svg'), 'utf8').includes('prefers-reduced-motion:reduce'));
assert(!/herokuapp|giphy|skillicons|readme-stats|contribution-grid-snake/.test(readme));
assert(!/System initializing|Hack the system|Santa-Monica/.test(readme));
assert(readme.includes('https://t.me/dev_blessed'));
assert(readme.includes('mailto:dev.blessed@yandex.com'));
assert(readme.includes('Sergey_Gaydaychuk_Fullstack_CV.pdf'));
assert(readme.includes('Sergey_Gaydaychuk_Python_CV.pdf'));
for (const file of fs.readdirSync(path.join(root, 'assets')).filter(f => f.endsWith('.svg'))) {
  const svg = fs.readFileSync(path.join(root, 'assets', file), 'utf8');
  assert(!/<script|onload=|<foreignObject|https?:\/\//.test(svg.replace('http://www.w3.org/2000/svg', '')));
  assert(/<title(?:\s|>)/.test(svg));
}
console.log(`PASS: ${references.length} image references, 14 case links, contacts, PDFs, reduced-motion fallback, self-contained SVGs.`);
