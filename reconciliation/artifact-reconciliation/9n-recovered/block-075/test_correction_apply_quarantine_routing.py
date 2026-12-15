from __future__ import annotations

from pathlib import Path

import pytest

from aletheia_forensis.runners.correction_apply import (
    ACTION_PROPOSE_MOVE,
    QUARANTINE_PREFIX,
    _compute_destination,
)


def test_quarantine_prefix_routes_to_drive_root_not_library_root(tmp_path: Path) -> None:
    # Simulate a "drive root" and a library under it.
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "Movies" / "A.mkv"
    current_abs.parent.mkdir(parents=True, exist_ok=True)
    current_abs.write_bytes(b"aaa")

    proposed_path = f"{QUARANTINE_PREFIX}/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"

    dest = _compute_destination(
        media_root=media_root,
        current_abs=current_abs,
        action_type=ACTION_PROPOSE_MOVE,
        proposed_path=proposed_path,
        proposed_name=None,
    )

    # Expected: drive_root/__aletheia_quarantine__/redundant/<id>/A.mkv
    assert dest == (
        drive_root
        / QUARANTINE_PREFIX
        / "redundant"
        / "66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
        / "A.mkv"
    )


def test_quarantine_prefix_does_not_double_nest(tmp_path: Path) -> None:
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "A.mkv"
    current_abs.write_bytes(b"aaa")

    proposed_path = f"{QUARANTINE_PREFIX}/{QUARANTINE_PREFIX}/redundant/x"

    dest = _compute_destination(
        media_root=media_root,
        current_abs=current_abs,
        action_type=ACTION_PROPOSE_MOVE,
        proposed_path=proposed_path,
        proposed_name=None,
    )

    # This is allowed as a literal subpath (we don't "normalize away" names),
    # but it must still be rooted at drive_root/__aletheia_quarantine__/...
    assert str(dest).startswith(str(drive_root / QUARANTINE_PREFIX))


@pytest.mark.parametrize(
    "bad",
    [
        "/absolute/path",
        "../traversal",
        "a/../b",
        r"\windows\absolute",
    ],
)
def test_proposed_path_rejects_absolute_or_traversal(tmp_path: Path, bad: str) -> None:
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "A.mkv"
    current_abs.write_bytes(b"aaa")

    with pytest.raises(Exception):
        _compute_destination(
            media_root=media_root,
            current_abs=current_abs,
            action_type=ACTION_PROPOSE_MOVE,
            proposed_path=bad,
            proposed_name=None,
        )
