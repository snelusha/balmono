from dataclasses import replace
from pathlib import Path

import pytest

from balmono.config import CONFIG
from balmono.source import validate_depth_sources, validate_source


def test_source_provenance(tmp_path: Path) -> None:
    font = validate_source(CONFIG)
    cmap = font.getBestCmap()
    assert font["name"].getDebugName(1) == "OpenMono"
    assert all(codepoint in cmap for codepoint in range(32, 127))
    assert len({font["hmtx"][cmap[codepoint]][0] for codepoint in range(32, 127)}) == 1

    tampered_path = tmp_path / "OpenMono-Regular.ttf"
    data = CONFIG.source_path.read_bytes()
    tampered_path.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))

    with pytest.raises(ValueError, match="checksum"):
        validate_source(replace(CONFIG, source_path=tampered_path))


def test_depth_source_provenance(tmp_path: Path) -> None:
    weights = {role: font["OS/2"].usWeightClass for role, font in validate_depth_sources(CONFIG).items()}
    assert weights == {"keyword": 700, "function": 600, "accent": 500, "comment": 300}

    tampered_path = tmp_path / "OpenMono-Bold.ttf"
    source = CONFIG.depth_sources["keyword"]
    data = source.path.read_bytes()
    tampered_path.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))

    with pytest.raises(ValueError, match="checksum"):
        validate_depth_sources(replace(CONFIG, depth_sources={"keyword": replace(source, path=tampered_path)}))
