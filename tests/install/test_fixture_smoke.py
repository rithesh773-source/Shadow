"""Smoke test that the tmp_shadow_home fixture works."""

from __future__ import annotations

from pathlib import Path

from shadow.core import config as config_mod


def test_fixture_redirects_default_config_dir(tmp_shadow_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_DIR == tmp_shadow_home
    assert tmp_shadow_home.exists()
    assert (tmp_shadow_home / ".state").exists()
    assert (tmp_shadow_home / ".state" / "models").exists()


def test_fixture_redirects_config_path(tmp_shadow_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_PATH == tmp_shadow_home / "config.toml"
