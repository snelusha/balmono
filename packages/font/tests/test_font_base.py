from fontTools.colorLib.builder import ColorPaletteType

from balmono.config import CONFIG
from balmono.font_builder import build_palettes, prepare_font
from balmono.source import validate_source
from balmono.themes import THEMES


def test_prepared_font_has_balmono_names_and_no_layout_rules() -> None:
    font = prepare_font(validate_source(CONFIG), CONFIG)

    assert font["name"].getDebugName(1) == "BalMono"
    assert font["name"].getDebugName(4) == "BalMono Regular"
    assert font["name"].getDebugName(6) == "BalMono-Regular"
    assert "GSUB" not in font
    assert "GPOS" not in font


def test_light_and_dark_palettes_hold_every_theme() -> None:
    palettes = build_palettes()

    assert tuple(theme.name for theme in THEMES) == ("GitHub", "One Dark")
    assert palettes.version == 1
    assert palettes.paletteTypes == [
        ColorPaletteType.USABLE_WITH_LIGHT_BACKGROUND,
        ColorPaletteType.USABLE_WITH_DARK_BACKGROUND,
    ]
    assert len(palettes.palettes) == 2
    light, dark = ([(color.red, color.green, color.blue) for color in palette] for palette in palettes.palettes)
    assert len(light) == len(dark) == 10
    assert (light[0], dark[0]) == ((215, 58, 73), (255, 123, 114))
    assert (light[5], dark[5]) == ((166, 38, 164), (198, 120, 221))
