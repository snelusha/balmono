from functools import cache
from pathlib import Path

import pytest
import uharfbuzz as hb
from fontTools.pens.areaPen import AreaPen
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


def shape_glyphs(font_path: Path, text: str, theme: float | None = None, depth: float = 0) -> tuple[list[str], list[int]]:
    font, face = load(font_path)
    harfbuzz_font = hb.Font(face)
    harfbuzz_font.set_variations({"DPTH": depth} if theme is None else {"DPTH": depth, "THME": theme})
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
        assert axes == [("THME", 0, 1, 2), ("DPTH", 0, 0, 100)]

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


def ink(font: TTFont, glyph: str, depth: float) -> float:
    glyphs = font.getGlyphSet(location={"DPTH": depth})
    pen = AreaPen(glyphs)
    glyphs[glyph].draw(pen)
    return abs(pen.value)


@pytest.mark.parametrize(
    ("text", "role", "change"),
    [("public", "keyword", 1), ("println(", "function", 1), ("int", "accent", 1), ("//ab", "comment", -1), ('"ab"', "string", 0)],
)
def test_depth_axis_changes_weight_by_role(artifacts: FontArtifacts, text: str, role: str, change: int) -> None:
    font = load(artifacts.ttf)[0]
    layers = font["COLR"].ColorLayers
    for theme in (1, 2):
        names = [name for name in shape_glyphs(artifacts.ttf, text, theme)[0] if name.endswith(role)]
        assert names
        for name in names:
            outline = layers[name][0].name
            flat, middle, deep = (ink(font, outline, depth) for depth in (0, 50, 100))
            if change:
                assert (flat < middle < deep) if change > 0 else (flat > middle > deep)
            else:
                assert flat == middle == deep


def test_depth_axis_keeps_roles_and_advances(artifacts: FontArtifacts) -> None:
    fixture = Path(__file__).parents[1] / "fixtures/example.bal"
    for text in filter(None, fixture.read_text().splitlines()):
        for theme in (0, 1, 2):
            flat = shape_glyphs(artifacts.ttf, text, theme)
            assert set(flat[1]) == {600}
            assert all(shape_glyphs(artifacts.ttf, text, theme, depth) == flat for depth in (50, 100))


def test_zero_depth_matches_regular(artifacts: FontArtifacts) -> None:
    font = load(artifacts.ttf)[0]
    cmap = font.getBestCmap()
    for codepoint in range(33, 127):
        regular = ink(font, cmap[codepoint], 0)
        for role in CONFIG.depth_sources:
            outline = font["COLR"].ColorLayers[role_glyph(cmap[codepoint], role)][0].name
            assert ink(font, outline, 0) == pytest.approx(regular, rel=0.01), (chr(codepoint), role)
