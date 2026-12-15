from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dev_file_location_index import build_file_map


def test_build_file_map_basic(tmp_path: Path) -> None:
    media = tmp_path / "media"
    (media / "Movies").mkdir(parents=True, exist_ok=True)
    (media / "Movies" / "A.mkv").write_bytes(b"aaa")
    (media / "Movies" / "B.mkv").write_bytes(b"bbb")

    m = build_file_map(media)
    assert isinstance(m, dict)
    assert len(m) == 2
    for fid, rels in m.items():
        assert fid.startswith("blake3:")
        assert isinstance(rels, list) and rels
        assert all(isinstance(x, str) and x for x in rels)
