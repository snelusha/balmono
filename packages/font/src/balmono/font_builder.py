from fontTools.colorLib.builder import ColorPaletteType, buildCPAL
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import C_P_A_L_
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
COLORED_ROLES = [role for role, index in ROLES.items() if index != 0xFFFF]


def role_glyph(base_glyph: str, role: str) -> str:
    return f"{base_glyph}.balmono.{role}"


def theme_glyph(base_glyph: str, theme: int, role: str) -> str:
    return f"{base_glyph}.balmono.theme{theme}.{role}"


def rgba(color: str) -> tuple[float, ...]:
    return (*(channel / 255 for channel in bytes.fromhex(color)), 1.0)


def build_palettes() -> C_P_A_L_.table_C_P_A_L_:
    """One light and one dark palette, each holding every theme's colors in turn."""
    return buildCPAL(
        [
            [rgba(color) for theme in THEMES for color in theme.light],
            [rgba(color) for theme in THEMES for color in theme.dark],
        ],
        paletteTypes=[ColorPaletteType.USABLE_WITH_LIGHT_BACKGROUND, ColorPaletteType.USABLE_WITH_DARK_BACKGROUND],
    )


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


def add_axes(font: TTFont) -> None:
    themes = [{"value": 0, "name": "Off"}, *({"value": value, "name": theme.name} for value, theme in enumerate(THEMES, 1))]
    themes[1]["flags"] = 0x2
    depths = [{"value": 0, "name": "Flat", "flags": 0x2}, {"value": 100, "name": "Deep"}]
    font["fvar"] = newTable("fvar")
    font["fvar"].axes = [
        build_axis(font, "THME", "Syntax theme", (0, 1, len(THEMES))),
        build_axis(font, "DPTH", "Syntax depth", (0, 0, 100)),
    ]
    font["gvar"] = newTable("gvar")
    font["gvar"].version = 1
    font["gvar"].reserved = 0
    font["gvar"].variations = {}
    buildStatTable(
        font,
        [
            {"tag": "THME", "name": "Syntax theme", "values": themes},
            {"tag": "DPTH", "name": "Syntax depth", "values": depths},
        ],
    )


def build_axis(font: TTFont, tag: str, name: str, limits: tuple[int, int, int]) -> Axis:
    axis = Axis()
    axis.axisTag = tag
    axis.minValue, axis.defaultValue, axis.maxValue = limits
    axis.axisNameID = font["name"].addMultilingualName({"en": name}, ttFont=font)
    return axis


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
