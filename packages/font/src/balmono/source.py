import hashlib

from fontTools.ttLib import TTFont

from balmono.config import BuildConfig, Source


def validate_source(config: BuildConfig) -> TTFont:
    return load(Source(config.source_path, config.source_sha256))


def validate_depth_sources(config: BuildConfig) -> dict[str, TTFont]:
    return {role: load(source) for role, source in config.depth_sources.items()}


def load(source: Source) -> TTFont:
    digest = hashlib.sha256(source.path.read_bytes()).hexdigest()
    if digest != source.sha256:
        raise ValueError("source font checksum does not match pinned provenance")

    font = TTFont(source.path)
    if "glyf" not in font:
        raise ValueError("source font must contain TrueType outlines")

    cmap = font.getBestCmap()
    required = range(32, 127)
    if any(codepoint not in cmap for codepoint in required):
        raise ValueError("source font is missing printable ASCII glyphs")

    advances = {font["hmtx"][cmap[codepoint]][0] for codepoint in required}
    if len(advances) != 1:
        raise ValueError("source font printable ASCII advances are not fixed")

    return font
