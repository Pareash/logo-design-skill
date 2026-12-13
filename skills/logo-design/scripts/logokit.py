#!/usr/bin/env python3
"""logokit — tools for building and checking logos as real vector paths.

Usage as a library:
    from logokit import word, glyph, render, sheet
    w = word("fonts/Manrope[wght].ttf", "cypherx", size=100, axes={"wght": 700}, tracking=-2)
    # w = {"glyphs":[{"char","d","x","adv"}...], "width", "ascent", "descent", "cap", "xh"}
    # edit any glyph's path "d" or drop it, then compose your SVG.

CLI:
    python3 logokit.py render in.svg out.png --size 512
    python3 logokit.py sheet out.png a.svg b.svg ...   # test sheet: large, 64/32/16 px, light+dark, 1-colour
"""
import os, re, subprocess, sys, io, tempfile
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen


@lru_cache(maxsize=64)
def _font(path, axes_key):
    f = TTFont(path)
    axes = dict(axes_key)
    if axes and "fvar" in f:
        from fontTools.varLib.instancer import instantiateVariableFont
        f = instantiateVariableFont(f, axes)
    return f


def word(font_path, text, size=100, axes=None, tracking=0.0, kern=True):
    """Outline text. Returns per-glyph SVG path data (y-down, baseline at y=0).
    tracking is in font-size units /1000 (like CSS letter-spacing in em*1000).
    Uses HarfBuzz shaping when installed (correct kerning, ligatures, Devanagari etc.)."""
    try:
        import uharfbuzz as hb
        return _word_hb(hb, font_path, text, size, axes or {}, tracking)
    except ImportError:
        pass
    f = _font(font_path, tuple(sorted((axes or {}).items())))
    upm = f["head"].unitsPerEm
    s = size / upm
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f["hmtx"]
    os2 = f["OS/2"]
    cap = getattr(os2, "sCapHeight", 0) or int(upm * 0.7)
    xh = getattr(os2, "sxHeight", 0) or int(upm * 0.5)
    glyphs, x = [], 0.0
    names = [cmap.get(ord(c)) for c in text]
    kp = _kern_pairs(f) if kern else {}
    for i, (c, gname) in enumerate(zip(text, names)):
        if gname is None:
            raise ValueError(f"glyph for {c!r} missing in {os.path.basename(font_path)}")
        pen = SVGPathPen(gs)
        tpen = TransformPen(pen, (s, 0, 0, -s, x, 0))
        gs[gname].draw(tpen)
        adv = hmtx[gname][0] * s
        glyphs.append({"char": c, "d": pen.getCommands(), "x": x, "adv": adv, "name": gname})
        k = kp.get((gname, names[i + 1])) if i + 1 < len(names) else 0
        x += adv + (k or 0) * s + tracking * size / 1000.0
    return {"glyphs": glyphs, "width": x - tracking * size / 1000.0,
            "ascent": f["hhea"].ascent * s, "descent": -f["hhea"].descent * s,
            "cap": cap * s, "xh": xh * s, "size": size}


def _word_hb(hb, font_path, text, size, axes, tracking):
    f = _font(font_path, tuple(sorted(axes.items())))
    upm = f["head"].unitsPerEm
    s = size / upm
    blob = hb.Blob.from_file_path(font_path)
    hfont = hb.Font(hb.Face(blob))
    if axes:
        hfont.set_variations(axes)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hfont, buf, {"kern": True, "liga": True})
    order = f.getGlyphOrder()
    gs = f.getGlyphSet()
    os2 = f["OS/2"]
    cap = getattr(os2, "sCapHeight", 0) or int(upm * 0.7)
    xh = getattr(os2, "sxHeight", 0) or int(upm * 0.5)
    glyphs, x = [], 0.0
    infos, poss = buf.glyph_infos, buf.glyph_positions
    for i, (info, pos) in enumerate(zip(infos, poss)):
        gname = order[info.codepoint]
        pen = SVGPathPen(gs)
        tpen = TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, -pos.y_offset * s))
        gs[gname].draw(tpen)
        adv = pos.x_advance * s
        ch = text[info.cluster] if info.cluster < len(text) else ""
        glyphs.append({"char": ch, "d": pen.getCommands(), "x": x, "adv": adv, "name": gname})
        x += adv + (tracking * size / 1000.0 if i < len(infos) - 1 else 0)
    return {"glyphs": glyphs, "width": x, "ascent": f["hhea"].ascent * s,
            "descent": -f["hhea"].descent * s, "cap": cap * s, "xh": xh * s, "size": size}


def _kern_pairs(f):
    """Simple pair kerning from GPOS PairPos format 1 (good enough for logotypes)."""
    out = {}
    if "GPOS" not in f:
        return out
    try:
        for lookup in f["GPOS"].table.LookupList.Lookup:
            for st in lookup.SubTable:
                st = getattr(st, "ExtSubTable", st)
                if getattr(st, "LookupType", None) != 2 or st.Format != 1:
                    continue
                for i, first in enumerate(st.Coverage.glyphs):
                    for pvr in st.PairSet[i].PairValueRecord:
                        v = getattr(pvr.Value1, "XAdvance", 0) if pvr.Value1 else 0
                        if v:
                            out[(first, pvr.SecondGlyph)] = v
    except Exception:
        pass
    return out


def bbox(d):
    """Exact bounds of an SVG path string (handles H/V/relative commands)."""
    from fontTools.svgLib.path import parse_path
    pen = BoundsPen(None)
    parse_path(d, pen)
    return pen.bounds or (0, 0, 0, 0)


def word_svg(w, fill="#000", dx=0, dy=0, skip=()):
    return "".join(f'<path d="{g["d"]}" fill="{fill}" transform="translate({dx:.2f},{dy:.2f})"/>'
                   for i, g in enumerate(w["glyphs"]) if i not in skip and g["d"])


def render(svg_path, png_path, size=512, bg=None):
    args = ["rsvg-convert", "-w", str(size), "-h", str(size), "--keep-aspect-ratio", svg_path, "-o", png_path]
    if bg:
        args[1:1] = ["-b", bg]
    subprocess.run(args, check=True)
    return png_path


def _lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _mono(svg_text, color, bg="#111111"):
    """One-colour version: dark/mid colours -> color, light colours (knockouts) -> bg."""
    def sub(m):
        attr, val = m.group(1), m.group(2)
        if not val.startswith("#"):
            return m.group(0)
        return f'{attr}="{bg if _lum(val) > 0.75 else color}"'
    return re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,6})"', sub, svg_text)


def _png(svg_text, w, h=None):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as tf:
        tf.write(svg_text)
    out = tf.name + ".png"
    args = ["rsvg-convert", "-w", str(w)] + (["-h", str(h)] if h else []) + ["--keep-aspect-ratio", tf.name, "-o", out]
    subprocess.run(args, check=True)
    from PIL import Image
    im = Image.open(out).convert("RGBA")
    os.unlink(tf.name); os.unlink(out)
    return im


def sheet(out_png, svgs, labels=None, icons=None):
    """Test sheet per logo row: full colour on light, mono on dark, then the icon (or logo) at 64/32/16 px."""
    from PIL import Image, ImageDraw, ImageFont
    rows, W, H = [], 1500, 260
    try:
        lab = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 20)
    except Exception:
        lab = ImageFont.load_default()
    for i, p in enumerate(svgs):
        src = open(p).read()
        row = Image.new("RGB", (W, H), "#ffffff")
        d = ImageDraw.Draw(row)
        d.rectangle([600, 0, 1100, H], fill="#111111")
        big = _png(src, 520, 200)
        row.paste(big, (40 + (520 - big.width) // 2, 30 + (200 - big.height) // 2), big)
        mono = _png(_mono(src, "#ffffff"), 440, 180)
        row.paste(mono, (630 + (440 - mono.width) // 2, 40 + (180 - mono.height) // 2), mono)
        ic_src = open(icons[i]).read() if icons and icons[i] else src
        xx = 1140
        for s in (64, 32, 16):
            im = _png(ic_src, s, s)
            row.paste(im, (xx, 110 - im.height // 2), im)
            xx += s + 30
        if labels:
            d.text((40, 228), labels[i], fill="#666", font=lab)
        rows.append(row)
    out = Image.new("RGB", (W, H * len(rows)), "#ffffff")
    for i, r in enumerate(rows):
        out.paste(r, (0, i * H))
        ImageDraw.Draw(out).line([0, i * H, W, i * H], fill="#dddddd", width=2)
    out.save(out_png)
    return out_png


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "render":
        size = int(sys.argv[sys.argv.index("--size") + 1]) if "--size" in sys.argv else 512
        render(sys.argv[2], sys.argv[3], size)
    elif cmd == "sheet":
        sheet(sys.argv[2], sys.argv[3:], [os.path.basename(p) for p in sys.argv[3:]])
    else:
        print(__doc__)
