"""Builds the Pauli Technology Corp. logo lockups in brand/.

The mark comes from src/components/LogoMark.astro and the lettering from the site's self-hosted
Michroma, converted to outlines so the SVGs render without the font installed.

Run from the repo root:
  nix-shell -p "python3.withPackages(ps: [ps.fonttools ps.brotli])" --run "python3 brand/generate.py"
PNGs are rasterised with ImageMagick (`magick`).
"""

import re
import subprocess
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "brand"
FONT = ROOT / "src/assets/fonts/michroma-400-latin.woff2"
MARK_SRC = ROOT / "src/components/LogoMark.astro"

INK = "#0a0d13"
PAPER = "#ede7dc"
AMBER = "#ffb45c"
NEON = "#ff3b4e"

# The mark's own viewBox in LogoMark.astro.
MARK_X, MARK_Y, MARK_W, MARK_H = 20, 12, 60, 75
TRACKING = 0.04  # matches the site's `corp` utility


def mark_parts():
    src = MARK_SRC.read_text()
    body = src[src.index("<svg") : src.index("</svg>")]
    body = body[body.index(">") + 1 :]
    neon = re.search(r"\{neon && (<rect[^>]*/>)\}", body).group(1)
    body = re.sub(r"\{neon && <rect[^>]*/>\}", "", body)
    groups = re.findall(r"<g [^>]*>.*?</g>", body, re.S)
    paper_fill, paper_stroke, windows = groups
    return paper_fill, paper_stroke, windows, neon


def mark_svg(fg, accents, mono_id=None):
    """fg: colour of towers and bridge. accents: keep amber windows and neon stripe.
    mono_id: cut the windows out of the towers instead of painting them (one-colour version)."""
    paper_fill, paper_stroke, windows, neon = mark_parts()
    paper_fill = paper_fill.replace(PAPER, fg)
    paper_stroke = paper_stroke.replace(PAPER, fg)
    # LogoMark.astro sets fill="none" on its root <svg>; the stroked bridge paths rely on it.
    paper_stroke = paper_stroke.replace("<g ", '<g fill="none" ', 1)
    if mono_id:
        holes = windows.replace(f'fill="{AMBER}"', 'fill="#000"')
        mask = (
            f'<mask id="{mono_id}" maskUnits="userSpaceOnUse" x="{MARK_X}" y="{MARK_Y}" width="{MARK_W}" height="{MARK_H}">'
            f'<rect x="{MARK_X}" y="{MARK_Y}" width="{MARK_W}" height="{MARK_H}" fill="#fff"/>{holes}</mask>'
        )
        return f'{mask}<g mask="url(#{mono_id})">{paper_fill}</g>{paper_stroke}'
    return paper_fill + paper_stroke + (windows + neon if accents else "")


class Lettering:
    def __init__(self):
        self.font = TTFont(FONT)
        self.upm = self.font["head"].unitsPerEm
        self.cap = self.font["OS/2"].sCapHeight
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.hmtx = self.font["hmtx"]

    def line(self, text, cap_height):
        """Returns (path d, width) for one line, origin at the left baseline."""
        scale = cap_height / self.cap
        track = TRACKING * self.upm
        x = 0.0
        pen = SVGPathPen(self.glyphs)
        names = [self.cmap[ord(c)] for c in text]
        for i, name in enumerate(names):
            self.glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x * scale, 0)))
            x += self.hmtx[name][0] + (track if i < len(names) - 1 else 0)
        return pen.getCommands(), x * scale


def svg_doc(width, height, content, background=None):
    bg = f'<rect width="{width:.2f}" height="{height:.2f}" fill="{background}"/>' if background else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.2f} {height:.2f}" '
        f'width="{width:.2f}" height="{height:.2f}" role="img" aria-label="Pauli Technology Corp.">'
        f"<title>Pauli Technology Corp.</title>{bg}{content}</svg>\n"
    )


def horizontal(text_font, fg, accents, background, mono_id):
    pad = 12
    cap = 15
    gap = 14
    d, text_w = text_font.line("PAULI TECHNOLOGY CORP.", cap)
    width = pad + MARK_W + gap + text_w + pad
    height = pad + MARK_H + pad
    mark = f'<g transform="translate({pad - MARK_X} {pad - MARK_Y})">{mark_svg(fg, accents, mono_id)}</g>'
    # Baseline sits so the capitals centre on the tower block (y 15 to 68 in mark units).
    baseline = pad + (41.5 - MARK_Y) + cap / 2
    text = f'<path transform="translate({pad + MARK_W + gap:.2f} {baseline:.2f})" d="{d}" fill="{fg}"/>'
    return svg_doc(width, height, mark + text, background)


def stacked(text_font, fg, accents, background, mono_id):
    pad = 12
    cap = 11
    gap = 12
    leading = cap * 1.75
    d1, w1 = text_font.line("PAULI TECHNOLOGY", cap)
    d2, w2 = text_font.line("CORP.", cap)
    width = pad + max(w1, MARK_W) + pad
    height = pad + MARK_H + gap + cap + leading + pad
    mark_x = (width - MARK_W) / 2
    mark = f'<g transform="translate({mark_x - MARK_X:.2f} {pad - MARK_Y})">{mark_svg(fg, accents, mono_id)}</g>'
    base1 = pad + MARK_H + gap + cap
    base2 = base1 + leading
    text = (
        f'<path transform="translate({(width - w1) / 2:.2f} {base1:.2f})" d="{d1}" fill="{fg}"/>'
        f'<path transform="translate({(width - w2) / 2:.2f} {base2:.2f})" d="{d2}" fill="{fg}"/>'
    )
    return svg_doc(width, height, mark + text, background)


VARIANTS = {
    # name: (foreground, keep accents, background, one-colour)
    "on-dark": (PAPER, True, INK, False),
    "light-transparent": (PAPER, True, None, False),
    "dark-transparent": (INK, True, None, False),
    "mono-light": (PAPER, False, None, True),
    "mono-dark": (INK, False, None, True),
}
PNG_WIDTH = {"horizontal": 800, "stacked": 480}


def main():
    font = Lettering()
    for layout, build in (("horizontal", horizontal), ("stacked", stacked)):
        for variant, (fg, accents, bg, mono) in VARIANTS.items():
            stem = f"pauli-technology-{layout}-{variant}"
            svg_path = OUT / f"{stem}.svg"
            svg_path.write_text(build(font, fg, accents, bg, f"{stem}-windows" if mono else None))
            for factor in (1, 2):
                width = PNG_WIDTH[layout] * factor
                suffix = "" if factor == 1 else "@2x"
                subprocess.run(
                    ["magick", "-background", "none", "-density", "600", str(svg_path), "-resize", f"{width}x", str(OUT / f"{stem}{suffix}.png")],
                    check=True,
                )
            print(stem)


if __name__ == "__main__":
    main()
