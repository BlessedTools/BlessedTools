const fs = require('node:fs');
const path = require('node:path');
const lucide = require('lucide');
const brands = require('simple-icons');

const root = path.resolve(__dirname, '..');
const out = path.join(root, 'assets');
fs.mkdirSync(out, { recursive: true });

function node([tag, attrs]) {
  return `<${tag} ${Object.entries(attrs).map(([k, v]) => `${k}="${v}"`).join(' ')}/>`;
}

function icon(name, color = 'currentColor', x = 0, y = 0, size = 24) {
  return `<g transform="translate(${x} ${y}) scale(${size / 24})" fill="none" stroke="${color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${lucide.icons[name].map(node).join('')}</g>`;
}

const styles = `<style>
  .surface{fill:#fff;stroke:#d9e0e5}.label{fill:#242b33}
  @media(prefers-color-scheme:dark){.surface{fill:#161b22;stroke:#303b46}.label{fill:#e6edf3}}
</style>`;

function svg(width, height, body, title) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img"><title>${title}</title>${styles}${body}</svg>\n`;
}

function save(name, value) { fs.writeFileSync(path.join(out, `${name}.svg`), value); }

for (const [file, text, glyph, width, primary] of [
  ['portfolio', 'Портфолио', 'ArrowUpRight', 157, true],
  ['telegram', 'Telegram', 'Send', 140, false],
  ['email', 'Написать на почту', 'Mail', 206, false]
]) {
  const fill = primary ? '#147858' : 'none';
  const textFill = primary ? ' fill="#ffffff"' : ' class="label"';
  save(file, svg(width, 42,
    `<rect x=".5" y=".5" width="${width - 1}" height="41" rx="6" ${primary ? `fill="${fill}"` : 'class="surface"'}/>` +
    icon(glyph, primary ? '#fff' : '#669c8c', 14, 11, 20) +
    `<text x="44" y="26.5" font-family="Segoe UI,Arial,sans-serif" font-size="14" font-weight="600"${textFill}>${text}</text>`, text));
}

for (const [file, key, label, width] of [
  ['python', 'siPython', 'Python', 111],
  ['typescript', 'siTypescript', 'TypeScript', 135],
  ['react', 'siReact', 'React', 104],
  ['fastapi', 'siFastapi', 'FastAPI', 115],
  ['postgresql', 'siPostgresql', 'PostgreSQL', 143],
  ['redis', 'siRedis', 'Redis', 101],
  ['docker', 'siDocker', 'Docker', 112],
  ['dotnet', 'siDotnet', '.NET', 98]
]) {
  const brand = brands[key];
  if (!brand) throw new Error(`Missing official icon: ${key}`);
  const color = ({ python: '#438bb8', typescript: '#3b9cde', react: '#36a3c2',
    fastapi: '#209987', postgresql: '#518ab8', redis: '#e65f59',
    docker: '#378ce0', dotnet: '#8b7bda' })[file];
  save(file, svg(width, 38,
    `<rect x=".5" y=".5" width="${width - 1}" height="37" rx="6" class="surface"/>` +
    `<svg x="11" y="9" width="20" height="20" viewBox="0 0 24 24"><path fill="${color}" d="${brand.path}"/></svg>` +
    `<text x="40" y="24" font-family="Segoe UI,Arial,sans-serif" font-size="13" font-weight="500" class="label">${label}</text>`, label));
}

for (const [name, glyph, color] of [
  ['workspace', 'PanelsTopLeft', '#30a77f'],
  ['parser', 'ListFilter', '#478fd5'],
  ['dialog', 'MessagesSquare', '#30a77f'],
  ['monitor', 'Activity', '#d08054'],
  ['car', 'CarFront', '#478fd5'],
  ['ai', 'BrainCircuit', '#30a77f']
]) save(`project-${name}`, svg(32, 32, icon(glyph, color, 3, 3, 26), name));

const heroNames = ['CodeXml', 'PanelsTopLeft', 'Bot', 'Workflow', 'ArrowUpRight'];
const cache = path.join(root, '.local');
fs.mkdirSync(cache, { recursive: true });
fs.writeFileSync(path.join(cache, 'hero-icons.json'), JSON.stringify(Object.fromEntries(
  heroNames.map(name => [name, lucide.icons[name]])
), null, 2) + '\n');

fs.writeFileSync(path.join(out, 'CREDITS.md'), `# Asset Credits\n\n` +
  `Profile design and animation: created for Sergey Gaydaychuk / BlessedTools.\n\n` +
  `- Icons: [Lucide](https://lucide.dev/), ISC license.\n` +
  `- Technology logos: [Simple Icons](https://simpleicons.org/), CC0; trademarks belong to their owners.\n` +
  `- Typeface: [Golos Text](https://github.com/googlefonts/golos-text), SIL Open Font License (see fonts/OFL.txt).\n`);

console.log('Generated 17 SVG assets and shared animation geometry.');
