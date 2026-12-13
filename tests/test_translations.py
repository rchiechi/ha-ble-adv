"""Translation files Unit Tests."""

# ruff: noqa: S101

import json
from pathlib import Path

import pytest

TRANSLATIONS = sorted((Path(__file__).parent.parent / "custom_components" / "ble_adv" / "translations").glob("*.json"))


@pytest.mark.parametrize("path", TRANSLATIONS, ids=lambda p: p.name)
def test_translation_is_valid_json(path: Path) -> None:
    """A translation file that is not valid JSON prevents the whole integration from being set up."""
    assert isinstance(json.loads(path.read_text(encoding="utf-8")), dict)


def test_translations_found() -> None:
    """Make sure the translation files are effectively checked."""
    assert any(path.name == "en.json" for path in TRANSLATIONS)
