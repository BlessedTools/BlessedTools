"""Build responsive, theme-aware animated SVGs. Run npm run assets first."""

import json
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
ICONS = json.loads((ROOT / ".local" / "hero-icons.json").read_text())


@lru_cache
def face(weight):
    return TTFont(OUT / "fonts" / f"GolosText-{weight}.ttf")


def text(x, y, value, size, color, weight="Regular"):
    # Outlined, licensed glyphs keep the intended typeface without font requests.
    font = face(weight)
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    ascent = font["OS/2"].sTypoAscender * scale
    pen = SVGPathPen(glyphs)
    cursor = x
    for char in value:
        name = cmap[ord(char)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, y + ascent)))
        cursor += glyphs[name].width * scale
    return f'<path fill="var(--{color})" d="{pen.getCommands()}"/>'


def icon(name, x, y, size, color):
    nodes = "".join(f'<{tag} ' + " ".join(f'{k}="{escape(str(v))}"' for k, v in attrs.items()) + "/>"
                    for tag, attrs in ICONS[name])
    return (f'<g transform="translate({x} {y}) scale({size/24})" fill="none" '
            f'stroke="var(--{color})" stroke-width="1.7" stroke-linecap="round" '
            f'stroke-linejoin="round">{nodes}</g>')


CSS = """
svg{--bg:#fff;--fg:#202831;--muted:#65717d;--line:#d8e1e6;--tile:#f6f8fa;
--green:#147858;--blue:#478fd5;--orange:#c07850;--main:#edf7f2;--outline:#b3d6c6}
@media(prefers-color-scheme:dark){svg{--bg:#0d1117;--fg:#edf2f7;--muted:#a3afbb;
--line:#303c46;--tile:#161e26;--green:#5bd9aa;--blue:#77b6f0;--orange:#e2a27d;
--main:#142a25;--outline:#397660}}
.wire{fill:none;stroke:var(--line);stroke-width:2}
.flow{fill:none;stroke-width:2;stroke-linecap:round;stroke-dasharray:16 84;
animation:route 6.5s linear infinite}
@keyframes route{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@media(prefers-reduced-motion:reduce){.flow{animation:none}}
"""


def make(mobile=False):
    width, height = (640, 406) if mobile else (1040, 304)
    title = "Сергей Гайдайчук. Fullstack / Python разработчик"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
             f'<title id="title">{title}</title>',
             '<desc id="desc">Веб-приложения, Telegram-боты и автоматизация. От задачи до работающего продукта.</desc>',
             f'<style>{CSS}</style><rect width="100%" height="100%" fill="var(--bg)"/>']
    if mobile:
        parts += [text(24, 16, "Fullstack / Python", 25, "green", "Medium"),
                  text(21, 64, "Сергей", 58, "fg", "SemiBold"),
                  text(21, 127, "Гайдайчук", 58, "fg", "SemiBold"),
                  text(24, 226, "Сайты, боты и автоматизация.", 25, "muted")]
        center = (513, 105, 54, "CodeXml", "green")
        nodes = [(594, 48, 34, "PanelsTopLeft", "blue"),
                 (594, 171, 34, "Bot", "green"), (447, 171, 34, "Workflow", "orange")]
        curves = ["M540 99C566 99 567 48 577 48", "M540 112C568 112 568 171 577 171",
                  "M499 132C499 153 447 139 447 154"]
        divider = 286
        labels = [(24, "PanelsTopLeft", "Веб-приложения", "blue"),
                  (236, "Bot", "Telegram-боты", "green"), (444, "Workflow", "Автоматизация", "orange")]
        for x, name, label, color in labels:
            parts += [icon(name, x, 310, 25, color), text(x, 343, label, 18, "fg", "Medium")]
    else:
        parts += [text(32, 21, "Fullstack / Python разработчик", 23, "green", "Medium"),
                  text(29, 65, "Сергей Гайдайчук", 58, "fg", "SemiBold"),
                  text(32, 159, "От задачи до работающего продукта.", 22, "muted")]
        center = (841, 106, 76, "CodeXml", "green")
        nodes = [(973, 47, 48, "PanelsTopLeft", "blue"),
                 (973, 184, 48, "Bot", "green"), (735, 184, 48, "Workflow", "orange")]
        curves = ["M879 98C925 98 914 47 949 47", "M879 116C925 116 915 184 949 184",
                  "M817 144C817 169 735 132 735 160"]
        divider = 228
        labels = [(32, "PanelsTopLeft", "Веб-приложения", "blue"),
                  (362, "Bot", "Telegram-боты", "green"), (700, "Workflow", "Автоматизация", "orange")]
        for x, name, label, color in labels:
            parts += [icon(name, x, 254, 24, color), text(x+39, 247, label, 20, "fg", "Medium")]
    margin = 24 if mobile else 32
    parts.append(f'<path d="M{margin} {divider}H{width-margin}" stroke="var(--line)"/>')
    for i, curve in enumerate(curves):
        color = ["blue", "green", "orange"][i]
        parts += [f'<path class="wire" d="{curve}"/>',
                  f'<path class="flow" d="{curve}" pathLength="100" '
                  f'stroke="var(--{color})" style="animation-delay:-{i*2.166}s"/>']
    for cx, cy, size, name, color in [center, *nodes]:
        main = name == "CodeXml"
        parts.append(f'<rect x="{cx-size/2}" y="{cy-size/2}" width="{size}" height="{size}" '
                     f'rx="8" fill="var(--{"main" if main else "tile"})" '
                     f'stroke="var(--{"outline" if main else "line"})"/>')
        glyph_size = size * .53
        parts.append(icon(name, cx-glyph_size/2, cy-glyph_size/2, glyph_size, color))
    parts.append("</svg>\n")
    name = f"header{'-mobile' if mobile else ''}.svg"
    (OUT / name).write_text("\n".join(parts), encoding="utf-8")
    static = "\n".join(parts).replace("animation:route 6.5s linear infinite", "animation:none")
    (OUT / name.replace('.svg', '-static.svg')).write_text(static, encoding="utf-8")
    print(f"{name}: {width}x{height}, {(OUT/name).stat().st_size:,} bytes")


if __name__ == "__main__":
    make()
    make(mobile=True)
