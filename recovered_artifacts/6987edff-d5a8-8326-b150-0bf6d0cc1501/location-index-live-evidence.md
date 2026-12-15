# FileLocationIndex live evidence and user constraints

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.raw.json` (blob `d778f0ae8f338e553075acd2a36af971ea54748f`); Markdown blob `2d97cc609027de25fa63279558e32ae89eb0c6b3`. Historical evidence only, not new authorization or runtime certification.

## Source user message `cb366b19-1549-4688-b460-53af1984a4d5`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q

====================================================== ERRORS ======================================================
___________________ ERROR collecting src/aletheia_forensis/tests/test_dev_file_location_index.py ___________________
ImportError while importing test module '/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_dev_file_location_index.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/tests/test_dev_file_location_index.py:5: in <module>
    from aletheia_forensis.dev_file_location_index import build_file_map
src/aletheia_forensis/dev_file_location_index.py:7: in <module>
    from aletheia_forensis.evidence.file_location_index import FileLocationIndex, persist_file_location_index_immutable
E   ImportError: cannot import name 'persist_file_location_index_immutable' from 'aletheia_forensis.evidence.file_location_index' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/file_location_index.py)
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_dev_file_location_index.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `8aca54ff-b874-4041-b375-08c518c55831`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:<POLICY>" \
  --evidence-snapshot-id "blake3:<EVIDENCE_SNAPSHOT>" \
  --toolchain-manifest-id "blake3:<TOOLCHAIN>"
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 105, in <module>
    main()
    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 80, in main
    idx = FileLocationIndex.build(
        evidence_snapshot_id=args.evidence_snapshot_id,
    ...<2 lines>...
        file_map=file_map,
    )
TypeError: FileLocationIndex.build() got an unexpected keyword argument 'file_map'
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `69340832-61e5-43b4-b96f-f04a7904ddc4`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    # Deterministic dict iteration for downstream conversions
    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
PY  main()_ == "__main__":", len(b))dict()) + b"\n"function found; not persisted>")"])h]:_ONLY)est_id")
(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:<POLICY>" \
  --evidence-snapshot-id "blake3:<EVIDENCE_SNAPSHOT>" \
  --toolchain-manifest-id "blake3:<TOOLCHAIN>"
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 85, in validate_schema_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: [] should be non-empty

Failed validating 'minItems' in schema['properties']['entries']:
    {'type': 'array',
     'minItems': 1,
     'items': {'$ref': '#/definitions/entry'}}

On instance['entries']:
    []

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 181, in <module>
    main()
    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 157, in main
    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
    ...<2 lines>...
        file_map=file_map,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 112, in _build_index
    return FileLocationIndex.build(**kwargs)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/file_location_index.py", line 107, in build
    validate_schema_strict("file_location_index", obj.to_dict())
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 87, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: [] should be non-empty

Failed validating 'minItems' in schema['properties']['entries']:
    {'type': 'array',
     'minItems': 1,
     'items': {'$ref': '#/definitions/entry'}}

On instance['entries']:
    []
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `04056a72-0a16-4245-a13d-0f97b9d2ace0`

the appropriate folder is /run/media/deck/20 TB/diagnosis_test/

---

## Source user message `3a8c92c3-34d5-489f-9010-d0298abeac24`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# (optional sanity) show some files exist
find "/run/media/deck/20 TB/diagnosis_test" -type f | head -n 40

# run the harness (SUBSTITUTE real ids)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-store-root "/run/media/deck/20 TB/diagnosis_test/evidence_store" \
  --policy-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --evidence-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --toolchain-manifest-id "blake3:PUT_REAL_64_HEX_HERE"
/run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
/run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv
/run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv
DEV_FILE_LOCATION_INDEX_SCAN
media_root: /run/media/deck/20 TB/diagnosis_test
unique_file_ids: 3
entry_count: 3
DEV_FILE_LOCATION_INDEX_OK
file_location_index_id: blake3:e298b5a7044eacfdbb5d552211434aca965f2feeb1c64423ec2ffe277cf425a0
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 144, in _try_persist
    return fn(evidence_store_root=evidence_store_root, obj=idx)
TypeError: persist_file_location_index() got an unexpected keyword argument 'obj'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 198, in <module>
    main()
    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 187, in main
    out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 146, in _try_persist
    return fn(root=evidence_store_root, obj=idx)  # type: ignore[misc]
TypeError: persist_file_location_index() got an unexpected keyword argument 'root'
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `efb2fcc5-70dc-4109-bdc4-137e2d57c22c`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/dev_file_location_index.py
cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import argparse
import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id


VIDEO_EXTS = (".mkv", ".mp4", ".avi", ".mov", ".m4v")


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith(VIDEO_EXTS):
                yield Path(root) / name


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _call_compat(fn: Any, candidates: Mapping[str, Any]) -> Any:
    """
PYTHONPATH=src ./.venv/bin/python -m pytest -qnv/bin/python -m py_compile src/aletheia_forensis/dev_file_location_in
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `92f3ab91-acf8-4d9a-a150-fe5eec1c6581`

  --policy-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --evidence-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --toolchain-manifest-id "blake3:PUT_REAL_64_HEX_HERE"

you're not expecting me to supply these correct?

---

## Source user message `50a92b55-3eb6-4f1e-99d3-775398d893d4`

you need to stop giving me blocks that have values you're expecting me to get. 
