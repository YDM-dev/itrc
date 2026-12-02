from pathlib import Path

from vrux.cli import DEFAULT_CONFIG, read_config


def test_packaged_config_matches_repository():
    root = Path(__file__).resolve().parents[1]
    assert read_config(DEFAULT_CONFIG) == read_config(root / "configs/default.yaml")
