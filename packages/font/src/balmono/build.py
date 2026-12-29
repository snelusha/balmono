import argparse
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path

from fontTools.colorLib.builder import buildCOLR
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

from balmono.config import BuildConfig, CONFIG
from balmono.depth import add_depth_glyphs
from balmono.font_builder import COLORED_ROLES, ROLES, add_axes, build_palettes, isolate_feature_variations, prepare_font, role_glyph, theme_glyph
from balmono.rules import compile_rules
from balmono.source import validate_depth_sources, validate_source
from balmono.themes import THEMES


@dataclass(frozen=True)
class FontArtifacts:
    ttf: Path
    woff2: Path


def build_font(config: BuildConfig, output_directory: Path) -> FontArtifacts:
    font = prepare_font(validate_source(config), config)
    cmap = font.getBestCmap()
    rules, features = compile_rules(cmap)
    base = [cmap[codepoint] for codepoint in range(32, 127)]
    variants = {role_glyph(name, role): (name, color) for role, color in ROLES.items() for name in base}
    variants.update({variant: (name, ROLES.get(role)) for variant, (name, role) in rules.variants.items()})
    # THME=1 uses the role glyphs directly; later themes swap in their own copies.
    for theme in range(2, len(THEMES) + 1):
        first_color = (theme - 1) * len(COLORED_ROLES)
        variants.update({theme_glyph(name, theme, role): (name, first_color + ROLES[role]) for role in COLORED_ROLES for name in base})
    add_axes(font)
    outlines = add_depth_glyphs(font, validate_depth_sources(config))
    order = list(font.getGlyphOrder())
    layers = {}
    for variant, (base_glyph, color) in variants.items():
        font["glyf"][variant] = deepcopy(font["glyf"][base_glyph])
        font["hmtx"][variant] = font["hmtx"][base_glyph]
        order.append(variant)
        if color is not None:
            role = None if color == ROLES["foreground"] else COLORED_ROLES[color % len(COLORED_ROLES)]
            layers[variant] = [(outlines.get((base_glyph, role), base_glyph), color)]
    font.setGlyphOrder(order)
    font["COLR"] = buildCOLR(layers, version=0)
    font["CPAL"] = build_palettes()
    addOpenTypeFeaturesFromString(font, features)
    isolate_feature_variations(font)
    output_directory.mkdir(parents=True, exist_ok=True)
    ttf = output_directory / f"{config.output_basename}.ttf"
    woff2 = output_directory / f"{config.output_basename}.woff2"
    font.save(ttf)
    font.flavor = "woff2"
    font.save(woff2)
    return FontArtifacts(ttf=ttf, woff2=woff2)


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
