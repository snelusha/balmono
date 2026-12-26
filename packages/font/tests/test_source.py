from dataclasses import replace
from pathlib import Path

import pytest

from balmono.config import CONFIG
from balmono.source import validate_source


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
