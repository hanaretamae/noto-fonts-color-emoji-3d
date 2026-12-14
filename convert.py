"""Use the 128 px PNGs from Noto 3D with Noto Color Emoji's Linux metrics."""

import struct
import sys

from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.BitmapGlyphMetrics import SmallGlyphMetrics
from fontTools.ttLib.tables.C_B_D_T_ import cbdt_bitmap_format_17
from fontTools.ttLib.tables.E_B_L_C_ import (
    SbitLineMetrics,
    Strike,
    eblc_index_sub_table_1,
)

# Noto Color Emoji uses 109 ppem, with 101 pixels above the baseline and 27 below.
# The 192 px strike would exceed the signed 8-bit CBDT bearing.
PPEM = 109
SIZE = 128


def convert(src, version, dest):
    font = TTFont(src, recalcTimestamp=False)
    if not font["name"].getDebugName(5).startswith(f"Version {version};"):
        raise ValueError("Unexpected upstream font version")
    if font["name"].getDebugName(1) != "Noto Color Emoji":
        raise ValueError("Unexpected font family")

    scale = PPEM / font["head"].unitsPerEm
    ascent = round(font["hhea"].ascent * scale)
    descent = round(font["hhea"].descent * scale)
    if ascent - descent != SIZE:
        raise ValueError("Upstream line metrics changed")

    images = font["sbix"].strikes[PPEM].glyphs
    bitmaps = {}
    for name in font.getGlyphOrder():
        image = images[name]
        if image.graphicType is None:
            continue
        if image.graphicType != "png " or struct.unpack(
            ">II", image.imageData[16:24]
        ) != (SIZE, SIZE):
            raise ValueError(f"Unexpected bitmap for {name}")
        glyph = cbdt_bitmap_format_17(None, None)
        glyph.imageData = image.imageData
        metrics = glyph.metrics = SmallGlyphMetrics()
        metrics.height = metrics.width = SIZE
        metrics.Advance = round(font["hmtx"][name][0] * scale)
        metrics.BearingX = (metrics.Advance - SIZE) // 2
        metrics.BearingY = ascent
        bitmaps[name] = glyph

    for strike in font["sbix"].strikes.values():
        if any(
            g.graphicType and name not in bitmaps for name, g in strike.glyphs.items()
        ):
            raise ValueError("The 128 px strike is missing glyphs")

    strike = Strike()
    table = strike.bitmapSizeTable
    table.ppemX = table.ppemY = PPEM
    table.bitDepth = 32
    table.colorRef = 0
    table.flags = 1
    line = table.hori = table.vert = SbitLineMetrics()
    line.ascender, line.descender = ascent, descent
    line.widthMax = max(g.metrics.Advance for g in bitmaps.values())
    line.caretSlopeNumerator = line.caretSlopeDenominator = line.caretOffset = 0
    line.minOriginSB = line.minAdvanceSB = line.maxBeforeBL = line.minAfterBL = 0
    line.pad1 = line.pad2 = 0

    index = eblc_index_sub_table_1(None, None)
    index.indexFormat = 1
    index.imageFormat = 17
    index.names = list(bitmaps)
    strike.indexSubTables = [index]
    font["CBLC"] = newTable("CBLC")
    font["CBDT"] = newTable("CBDT")
    font["CBLC"].version = font["CBDT"].version = 3.0
    font["CBLC"].strikes = [strike]
    font["CBDT"].strikeData = [bitmaps]

    # sbix includes placeholder rectangles that must not be rendered as outlines.
    for tag in ("sbix", "glyf", "loca"):
        del font[tag]
    font.save(dest)


if __name__ == "__main__":
    convert(*sys.argv[1:])
