import argparse
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path

from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

from balmono.config import BuildConfig, CONFIG
from balmono.font_builder import ROLES, add_theme_axis, isolate_feature_variations, prepare_font, role_glyph
from balmono.rules import compile_rules
from balmono.source import validate_source
from balmono.themes import THEMES


@dataclass(frozen=True)
class FontArtifacts:
    ttf: Path
    woff2: Path
    glyph_count: int


def build_font(config: BuildConfig, output_directory: Path) -> FontArtifacts:
    font = prepare_font(validate_source(config), config)
    cmap = font.getBestCmap()
    rules, features = compile_rules(cmap)
    base = [cmap[codepoint] for codepoint in range(32, 127)]
    variants = {role_glyph(name, role): (name, role) for role in ROLES for name in base}
    variants.update(rules.variants)
    order = list(font.getGlyphOrder())
    layers = {}
    for variant, (base_glyph, role) in variants.items():
        font["glyf"][variant] = deepcopy(font["glyf"][base_glyph])
        font["hmtx"][variant] = font["hmtx"][base_glyph]
        order.append(variant)
        if role != "plain":
            layers[variant] = [(base_glyph, ROLES[role])]
    font.setGlyphOrder(order)
    font["COLR"] = buildCOLR(layers, version=0)
    font["CPAL"] = buildCPAL(
        [[tuple(int(color[index : index + 2], 16) / 255 for index in (0, 2, 4)) + (1.0,) for color in theme.colors] for theme in THEMES],
        paletteTypes=[theme.palette_type for theme in THEMES],
    )
    add_theme_axis(font)
    addOpenTypeFeaturesFromString(font, features)
    isolate_feature_variations(font)
    output_directory.mkdir(parents=True, exist_ok=True)
    ttf = output_directory / f"{config.output_basename}.ttf"
    woff2 = output_directory / f"{config.output_basename}.woff2"
    font.save(ttf)
    font.flavor = "woff2"
    font.save(woff2)
    return FontArtifacts(ttf=ttf, woff2=woff2, glyph_count=len(order))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--version", action="store_true")
    arguments = parser.parse_args()
    if arguments.version:
        print(CONFIG.version)
        return
    if arguments.output_dir is None:
        parser.error("--output-dir is required")
    build_font(CONFIG, arguments.output_dir)


if __name__ == "__main__":
    main()
