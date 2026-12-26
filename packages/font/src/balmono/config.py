from dataclasses import dataclass
from pathlib import Path

OUTPUT_BASENAME = "BalMono-Regular"


@dataclass(frozen=True)
class BuildConfig:
    output_basename: str
    family_name: str
    version: str
    source_path: Path
    source_sha256: str


ROOT = Path(__file__).resolve().parents[2]
CONFIG = BuildConfig(
    output_basename=OUTPUT_BASENAME,
    family_name="BalMono",
    version="0.1.0",
    source_path=ROOT / "vendor" / "openmono" / "OpenMono-Regular.ttf",
    source_sha256="bbda8a0991d8b6383c5c47dd4b77dbe7520bc8ccb4cf053958222bca2421be5b",
)
