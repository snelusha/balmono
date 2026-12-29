from dataclasses import dataclass
from pathlib import Path

OUTPUT_BASENAME = "BalMono-Regular"


@dataclass(frozen=True)
class Source:
    path: Path
    sha256: str


@dataclass(frozen=True)
class BuildConfig:
    output_basename: str
    family_name: str
    version: str
    source_path: Path
    source_sha256: str
    # The weight each role reaches at DPTH=100. Other roles stay Regular.
    depth_sources: dict[str, Source]


ROOT = Path(__file__).resolve().parents[2]
OPENMONO = ROOT / "vendor" / "openmono"
CONFIG = BuildConfig(
    output_basename=OUTPUT_BASENAME,
    family_name="BalMono",
    version="0.2.0",
    source_path=OPENMONO / "OpenMono-Regular.ttf",
    source_sha256="bbda8a0991d8b6383c5c47dd4b77dbe7520bc8ccb4cf053958222bca2421be5b",
    depth_sources={
        "keyword": Source(OPENMONO / "OpenMono-Bold.ttf", "a7ac8e6efbd3b408a406336d73afa5a260c741aa21fa08662f2b0831a59e591c"),
        "function": Source(OPENMONO / "OpenMono-SemiBold.ttf", "fed7594185931abb3428365ff8e4c95636adc9bfd5140ee6a50334d6081e4fc9"),
        "accent": Source(OPENMONO / "OpenMono-Medium.ttf", "43f30eaee7a72d2c09597b88f972914948f5fbbff12707eebc2e88856f5ae7b7"),
        "comment": Source(OPENMONO / "OpenMono-Light.ttf", "86257cdee83af7305924051c51b79a9d73c7c09cb942a41429d89296ced3ab86"),
    },
)
