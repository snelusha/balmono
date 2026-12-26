from copy import deepcopy

from fontTools.colorLib.builder import ColorPaletteType

from balmono.config import CONFIG
from balmono.font_builder import ROLES, add_role_variants, prepare_font, role_glyph
from balmono.source import validate_source
from balmono.themes import THEMES


def test_prepared_font_has_two_palettes_and_role_variants() -> None:
    source = validate_source(CONFIG)
    font = prepare_font(deepcopy(source), CONFIG)
    add_role_variants(font, ROLES)

    assert tuple(theme.name for theme in THEMES) == ("github-light", "github-dark")
    assert font["name"].getDebugName(1) == "BalMono"
    assert font["name"].getDebugName(4) == "BalMono Regular"
    assert font["name"].getDebugName(6) == "BalMono-Regular"
    assert font["COLR"].version == 0
    assert font["CPAL"].version == 1
    assert font["CPAL"].paletteTypes == [
        ColorPaletteType.USABLE_WITH_LIGHT_BACKGROUND,
        ColorPaletteType.USABLE_WITH_DARK_BACKGROUND,
    ]
    assert len(font["CPAL"].palettes) == 2
    assert (font["CPAL"].palettes[0][0].red, font["CPAL"].palettes[0][0].green, font["CPAL"].palettes[0][0].blue) == (215, 58, 73)
    assert (font["CPAL"].palettes[1][0].red, font["CPAL"].palettes[1][0].green, font["CPAL"].palettes[1][0].blue) == (255, 123, 114)

    glyph = source.getBestCmap()[ord("p")]
    variant = role_glyph(glyph, "keyword")
    assert font["hmtx"][variant] == source["hmtx"][glyph]
    assert variant in font["COLR"].ColorLayers
    assert "GSUB" not in font
    assert "GPOS" not in font
