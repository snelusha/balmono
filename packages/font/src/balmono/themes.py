from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    """Colors for keyword, string, comment, accent and function, in that order."""

    name: str
    light: tuple[str, ...]
    dark: tuple[str, ...]


# A theme's position is its THME value, counting from 1. THME=0 turns highlighting off.
THEMES = (
    Theme(
        "GitHub",
        light=("d73a49", "032f62", "6a737d", "005cc5", "6f42c1"),
        dark=("ff7b72", "a5d6ff", "8b949e", "79c0ff", "d2a8ff"),
    ),
    Theme(
        "One Dark",
        light=("a626a4", "50a14f", "a0a1a7", "986801", "4078f2"),
        dark=("c678dd", "98c379", "5c6370", "d19a66", "61afef"),
    ),
)
