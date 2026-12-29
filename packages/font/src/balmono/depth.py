from array import array

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import ttProgram
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.TupleVariation import TupleVariation

from balmono.outlines import Contour, fit_contours, read_contours

type Coordinates = list[tuple[int, int]]

PHANTOM_POINTS = [(0, 0)] * 4


def depth_glyph(base_glyph: str, role: str) -> str:
    return f"{base_glyph}.balmono.depth.{role}"


def coordinates(contours: list[Contour]) -> Coordinates:
    return [(round(x), round(y)) for contour in contours for segment in contour for x, y in segment[:-1]]


def build_glyph(contours: list[Contour]) -> Glyph:
    glyph = Glyph()
    glyph.numberOfContours = len(contours)
    glyph.endPtsOfContours = []
    flags = array("B")
    for contour in contours:
        for segment in contour:
            flags.extend((1,) if len(segment) == 2 else (1, 0))
        glyph.endPtsOfContours.append(len(flags) - 1)
    glyph.coordinates = GlyphCoordinates(coordinates(contours))
    glyph.flags = flags
    glyph.program = ttProgram.Program()
    glyph.program.fromBytecode(b"")
    return glyph


def add_depth_glyphs(font: TTFont, weights: dict[str, TTFont]) -> dict[tuple[str, str], str]:
    """Add an outline per role that moves from Regular to the role's weight along DPTH."""
    cmap = font.getBestCmap()
    variations = font["gvar"].variations
    order = list(font.getGlyphOrder())
    names = {}
    for role, weight in weights.items():
        weight_cmap = weight.getBestCmap()
        for codepoint in range(33, 127):
            base = cmap[codepoint]
            contours = read_contours(font, base)
            fitted = fit_contours(contours, read_contours(weight, weight_cmap[codepoint]))
            name = names[base, role] = depth_glyph(base, role)
            glyph = font["glyf"][name] = build_glyph(contours)
            glyph.recalcBounds(font["glyf"])
            font["hmtx"][name] = (font["hmtx"][base][0], glyph.xMin)
            deltas = [(bx - ax, by - ay) for (ax, ay), (bx, by) in zip(coordinates(contours), coordinates(fitted))]
            variations[name] = [TupleVariation({"DPTH": (0, 1, 1)}, deltas + PHANTOM_POINTS)]
            order.append(name)
    font.setGlyphOrder(order)
    return names
