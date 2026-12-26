from copy import deepcopy

from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._f_v_a_r import Axis

from balmono.config import BuildConfig
from balmono.themes import THEMES

ROLES = {
    "keyword": 0,
    "string": 1,
    "comment": 2,
    "accent": 3,
    "function": 4,
    "foreground": 0xFFFF,
}


def role_glyph(base_glyph: str, role: str) -> str:
    return f"{base_glyph}.balmono.{role}"


def prepare_font(font: TTFont, config: BuildConfig) -> TTFont:
    for tag in ("GSUB", "GPOS", "GDEF", "DSIG"):
        if tag in font:
            del font[tag]

    names = {
        1: config.family_name,
        2: "Regular",
        3: f"{config.family_name}-{config.version}",
        4: f"{config.family_name} Regular",
        5: f"Version {config.version}; based on OpenMono",
        6: f"{config.family_name}-Regular",
        10: f"{config.family_name}: a monospace font with built-in Ballerina syntax highlighting, based on OpenMono.",
        16: config.family_name,
        17: "Regular",
    }
    for record in font["name"].names:
        if record.nameID in names:
            record.string = names[record.nameID].encode(record.getEncoding())
    font["OS/2"].achVendID = "    "
    return font


def add_theme_axis(font: TTFont) -> None:
    axis = Axis()
    axis.axisTag = "THME"
    axis.minValue, axis.defaultValue, axis.maxValue = 0, 1, 1
    axis.axisNameID = font["name"].addMultilingualName({"en": "Syntax theme"}, ttFont=font)
    font["fvar"] = newTable("fvar")
    font["fvar"].axes = [axis]
    # The axis swaps glyphs, never outlines, but renderers expect gvar beside fvar.
    font["gvar"] = newTable("gvar")
    font["gvar"].version = 1
    font["gvar"].reserved = 0
    font["gvar"].variations = {}
    buildStatTable(
        font,
        [{"tag": "THME", "name": "Syntax theme", "values": [{"value": 0, "name": "Off"}, {"value": 1, "name": "GitHub", "flags": 0x2}]}],
    )


def isolate_feature_variations(font: TTFont) -> None:
    """Make each variation replace its feature's lookups; feaLib only appends to them."""
    table = font["GSUB"].table
    features = table.FeatureList.FeatureRecord
    for variation in table.FeatureVariations.FeatureVariationRecord:
        for substitution in variation.FeatureTableSubstitution.SubstitutionRecord:
            inherited = features[substitution.FeatureIndex].Feature.LookupCount
            alternate = substitution.Feature
            alternate.LookupListIndex = alternate.LookupListIndex[inherited:]
            alternate.LookupCount = len(alternate.LookupListIndex)


def add_role_variants(font: TTFont, roles: dict[str, int]) -> None:
    cmap = font.getBestCmap()
    base_glyphs = [cmap[codepoint] for codepoint in range(32, 127)]
    order = list(font.getGlyphOrder())
    layers = {}
    for role, palette_index in roles.items():
        for glyph in base_glyphs:
            variant = role_glyph(glyph, role)
            font["glyf"][variant] = deepcopy(font["glyf"][glyph])
            font["hmtx"][variant] = font["hmtx"][glyph]
            order.append(variant)
            layers[variant] = [(glyph, palette_index)]
    font.setGlyphOrder(order)
    font["COLR"] = buildCOLR(layers, version=0)
    font["CPAL"] = buildCPAL(
        [
            [tuple(int(color[index : index + 2], 16) / 255 for index in (0, 2, 4)) + (1.0,) for color in theme.colors]
            for theme in THEMES
        ],
        paletteTypes=[theme.palette_type for theme in THEMES],
    )
