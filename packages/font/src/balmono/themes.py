from dataclasses import dataclass

from fontTools.colorLib.builder import ColorPaletteType


@dataclass(frozen=True)
class Theme:
    name: str
    colors: tuple[str, ...]
    palette_type: ColorPaletteType


THEMES = (
    Theme(
        "github-light",
        ("d73a49", "032f62", "6a737d", "005cc5", "6f42c1"),
        ColorPaletteType.USABLE_WITH_LIGHT_BACKGROUND,
    ),
    Theme(
        "github-dark",
        ("ff7b72", "a5d6ff", "8b949e", "79c0ff", "d2a8ff"),
        ColorPaletteType.USABLE_WITH_DARK_BACKGROUND,
    ),
)
