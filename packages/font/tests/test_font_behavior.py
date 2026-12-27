from functools import cache
from pathlib import Path

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

from balmono.build import FontArtifacts, build_font
from balmono.config import CONFIG
from balmono.font_builder import role_glyph


@pytest.fixture(scope="module")
def artifacts(tmp_path_factory: pytest.TempPathFactory) -> FontArtifacts:
    return build_font(CONFIG, tmp_path_factory.mktemp("font"))


@cache
def load(font_path: Path) -> tuple[TTFont, hb.Face]:
    return TTFont(font_path), hb.Face(font_path.read_bytes())


def shape_glyphs(font_path: Path, text: str, theme: float | None = None) -> tuple[list[str], list[int]]:
    font, face = load(font_path)
    harfbuzz_font = hb.Font(face)
    if theme is not None:
        harfbuzz_font.set_variations({"THME": theme})
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(harfbuzz_font, buffer, {"ccmp": True, "liga": False, "calt": False})
    names = [font.getGlyphOrder()[item.codepoint] for item in buffer.glyph_infos]
    return names, [position.x_advance for position in buffer.glyph_positions]


def shape(font_path: Path, text: str, theme: float | None = None) -> tuple[list[str], list[int]]:
    names, advances = shape_glyphs(font_path, text, theme)
    return [name.rsplit(".", 1)[-1] if "." in name else "plain" for name in names], advances


def shape_roles(font_path: Path, text: str, theme: float | None = None) -> list[str]:
    return shape(font_path, text, theme)[0]


def test_font_outputs_and_highlights_ballerina(artifacts: FontArtifacts) -> None:
    assert artifacts.ttf.name == "BalMono-Regular.ttf"
    assert artifacts.woff2.name == "BalMono-Regular.woff2"
    assert shape_roles(artifacts.ttf, "public") == ["keyword"] * 6
    assert shape_roles(artifacts.ttf, "checkResult") == ["plain"] * 11
    assert shape_roles(artifacts.ttf, "println()") == ["function"] * 7 + ["plain"] * 2
    assert shape_roles(artifacts.ttf, '"return" // check') == ["string"] * 8 + ["plain"] + ["comment"] * 8


def test_role_variants_are_colored_and_keep_metrics(artifacts: FontArtifacts) -> None:
    font = load(artifacts.ttf)[0]
    glyph = font.getBestCmap()[ord("p")]
    variant = role_glyph(glyph, "keyword")
    assert font["COLR"].version == 0
    assert variant in font["COLR"].ColorLayers
    assert font["hmtx"][variant] == font["hmtx"][glyph]


def test_theme_axis_turns_highlighting_off(artifacts: FontArtifacts) -> None:
    for path in (artifacts.ttf, artifacts.woff2):
        axes = [(axis.axisTag, axis.minValue, axis.defaultValue, axis.maxValue) for axis in TTFont(path)["fvar"].axes]
        assert axes == [("THME", 0, 1, 2)]

    for text in ("public", '"return"', "// check", "println()", "42"):
        plain, advances = shape(artifacts.ttf, text, theme=0)
        assert plain == ["plain"] * len(text)
        assert advances == [600] * len(text)
        assert shape_roles(artifacts.ttf, text, theme=0.5) == plain

        themed = shape(artifacts.ttf, text, theme=1)
        assert themed == shape(artifacts.ttf, text)
        assert themed[1] == advances
        assert themed[0] != plain


def shape_colors(font_path: Path, text: str, theme: float) -> list[int | None]:
    layers = load(font_path)[0]["COLR"].ColorLayers
    colors = [layers[name][0].colorID if name in layers else None for name in shape_glyphs(font_path, text, theme)[0]]
    return [None if color == 0xFFFF else color for color in colors]


def test_theme_axis_selects_color_theme(artifacts: FontArtifacts) -> None:
    fixture = Path(__file__).parents[1] / "fixtures/example.bal"
    colored = ("public", '"return" // check', "println()", "42", "string `a ${b} c`")
    for text in (*filter(None, fixture.read_text().splitlines()), *colored):
        github = shape_colors(artifacts.ttf, text, 1)
        assert all(color is None or color < 5 for color in github)
        assert shape_colors(artifacts.ttf, text, 2) == [None if color is None else color + 5 for color in github]
        assert shape(artifacts.ttf, text, theme=2) == shape(artifacts.ttf, text, theme=1)
        assert text not in colored or any(color is not None for color in github)

    # Values in between use the nearest theme.
    for between, nearest in ((1.4, 1), (1.6, 2)):
        assert shape_colors(artifacts.ttf, "public", between) == shape_colors(artifacts.ttf, "public", nearest)
