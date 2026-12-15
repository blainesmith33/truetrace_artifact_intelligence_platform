# Removable media tests, actual source and output

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.raw.json` (blob `0a1d25cff99349838c6a2ca64756be142de92d31`); Markdown blob `6beb6a213814abc321e09c54d6c933ac4f61d369`. Historical evidence only, not new authorization or runtime certification.

## Source user message `704bbffc-1098-4dec-af9b-8c8b605c5332`

(deck@steamdeck aletheia-forensis)$ cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import os, tempfile
from pathlib import Path

d = Path(".").resolve()
print("dir:", d)

fd, name = tempfile.mkstemp(dir=d, prefix="tmp_probe_", suffix=".bin")
os.write(fd, b"abc")
os.fsync(fd)
os.close(fd)

p = Path(name)
print("tmp_exists_after_close:", p.exists(), "path:", p)

target = d / "tmp_probe_target.bin"
try:
    os.replace(p, target)
    print("replace_ok:", target.exists())
except Exception as e:
    print("replace_error:", repr(e))
    print("tmp_exists_at_replace_time:", p.exists())
PY
dir: /run/media/deck/20 TB/diagnosis_test/objects/blake3
tmp_exists_after_close: True path: /run/media/deck/20 TB/diagnosis_test/objects/blake3/tmp_probe_7z9vkri_.bin
replace_ok: True
(deck@steamdeck blake3)$ 

---

## Source user message `9b29b62e-e93a-4af1-8560-33a4edaf601e`

(deck@steamdeck blake3)$ cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import os
from pathlib import Path

d = Path(".").resolve()
bad = d / "blake3:colon_test.txt"
good = d / "blake3_colon_test.txt"

def try_create(p: Path) -> None:
    try:
        p.write_bytes(b"x")
        print("create_ok:", p.name)
        p.unlink()
    except Exception as e:
        print("create_err:", p.name, repr(e))

try_create(good)
try_create(bad)

# Also test rename INTO a colon filename
src = d / "rename_src.txt"
src.write_bytes(b"y")
try:
    os.replace(src, bad)
    print("replace_into_colon_ok:", bad.exists())
    if bad.exists():
        bad.unlink()
except Exception as e:
    print("replace_into_colon_err:", repr(e))
    if src.exists():
        src.unlink()
PY
create_ok: blake3_colon_test.txt
create_err: blake3:colon_test.txt FileNotFoundError(2, 'No such file or directory')
replace_into_colon_err: FileNotFoundError(2, 'No such file or directory')
(deck@steamdeck blake3)$ 

---

## Source user message `34e40624-f00a-4b25-87be-cbb40d517da0`

(deck@steamdeck blake3)$ cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(snapshot_or_object_id: str) -> str:
    # External filesystems (exFAT/NTFS) often disallow ':' in filenames.
    # IDs remain unchanged inside the JSON; only the filename is encoded.
    return snapshot_or_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
PY      raiseassxception:ink()ame)e:path)(f"Atomic temp file vanished before replace: {tmp_path}")")
(deck@steamdeck blake3)$ PYTHONPATH=src /home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python - <<'PY'
from __future__ import annotations
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py")
s = p.read_text(encoding="utf-8")

# Replace common expectation patterns if present.
s2 = s.replace('f"{qo.quality_object_id}.json"', 'f"{qo.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object.quality_object_id}.json"', 'f"{quality_object.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object_id}.json"', 'f"{quality_object_id.replace(\':\', \'_\')}.json"')

if s2 == s:
    print("NO_CHANGES_MADE (test file did not match expected patterns)")
else:
    p.write_text(s2, encoding="utf-8")
    print("UPDATED:", p)
PY
NO_CHANGES_MADE (test file did not match expected patterns)
(deck@steamdeck blake3)$ 

---

## Source user message `4db1a53e-9c1b-4827-9a7c-10bec60b2a21`

(deck@steamdeck blake3)$ PYTHONPATH=src /home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python -m py_compile \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py
echo "exit_code=$?"
exit_code=0
(deck@steamdeck blake3)$ rg -n "quality_object_id|\.json|objects/blake3" \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py
17:    quality_object_id: str
23:        return obj.quality_object_id
52:def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
103:        quality_object_id: str
(deck@steamdeck blake3)$ 

---

## Source user message `a5c82097-5aa0-494b-96ce-15a0bf7db08f`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py
....                                                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ nl -ba /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py | sed -n '1,220p'
     1  from __future__ import annotations
     2
     3  from dataclasses import dataclass
     4  from pathlib import Path
     5
     6  import pytest
     7
     8  from aletheia_forensis.quality.persist import (
     9      persist_quality_object,
    10      QualityPersistenceCollisionError,
    11      QualityPersistenceDeterminismError,
    12  )
    13
    14
    15  @dataclass(frozen=True)
    16  class _StubQualityObject:
    17      quality_object_id: str
    18      payload: dict
    19
    20      @classmethod
    21      def compute_id(cls, obj: "_StubQualityObject") -> str:
    22          # Deterministic for test: declared id must match recomputed id
    23          return obj.quality_object_id
    24
    25      def to_canonical_json(self) -> str:
    26          # Deterministic stable JSON
    27          import json
    28
    29          return json.dumps(self.payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    30
    31
    32  def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    33      # Ensure validator (if imported) does not interfere with stub object.
    34      try:
    35          import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
    36          monkeypatch.setattr(
    37              "aletheia_forensis.quality.persist.validate_quality_object",
    38              lambda _qo: None,
    39              raising=False,
    40          )
    41      except Exception:
    42          pass
    43
    44      root = tmp_path / "evidence_store"
    45      qo = _StubQualityObject("blake3:" + "a" * 64, {"k": 1})
    46
    47      p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    48      assert p.exists()
    49      assert p.read_text("utf-8") == qo.to_canonical_json()
    50
    51
    52  def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    53      try:
    54          monkeypatch.setattr(
    55              "aletheia_forensis.quality.persist.validate_quality_object",
    56              lambda _qo: None,
    57              raising=False,
    58          )
    59      except Exception:
    60          pass
    61
    62      root = tmp_path / "evidence_store"
    63      qo = _StubQualityObject("blake3:" + "b" * 64, {"k": 1})
    64
    65      p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    66      p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    67      assert p1 == p2
    68      assert p1.exists()
    69
    70
    71  def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    72      try:
    73          monkeypatch.setattr(
    74              "aletheia_forensis.quality.persist.validate_quality_object",
    75              lambda _qo: None,
    76              raising=False,
    77          )
    78      except Exception:
    79          pass
    80
    81      root = tmp_path / "evidence_store"
    82      qid = "blake3:" + "c" * 64
    83      qo1 = _StubQualityObject(qid, {"k": 1})
    84      qo2 = _StubQualityObject(qid, {"k": 2})  # same ID, different bytes
    85
    86      persist_quality_object(root_evidence_dir=root, quality_object=qo1)
    87      with pytest.raises(QualityPersistenceCollisionError):
    88          persist_quality_object(root_evidence_dir=root, quality_object=qo2)
    89
    90
    91  def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    92      try:
    93          monkeypatch.setattr(
    94              "aletheia_forensis.quality.persist.validate_quality_object",
    95              lambda _qo: None,
    96              raising=False,
    97          )
    98      except Exception:
    99          pass
   100
   101      @dataclass(frozen=True)
   102      class _BadDeterminism:
   103          quality_object_id: str
   104
   105          @classmethod
   106          def compute_id(cls, obj: "_BadDeterminism") -> str:
   107              return "blake3:" + "d" * 64  # does NOT match declared
   108
   109          def to_canonical_json(self) -> str:
   110              return "{}"
   111
   112      root = tmp_path / "evidence_store"
   113      qo = _BadDeterminism("blake3:" + "e" * 64)
   114
   115      with pytest.raises(QualityPersistenceDeterminismError):
   116          persist_quality_object(root_evidence_dir=root, quality_object=qo)
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
(deck@steamdeck aletheia-forensis)$ ls -1 "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | head -n 20
ls: cannot access '/run/media/deck/20 TB/diagnosis_test/objects/blake3': No such file or directory
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8f641c34-047d-48b0-8a5f-bd80172b9d3b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "1) root exists?" && ls -ld "/run/media/deck/20 TB/diagnosis_test" && \
echo && echo "2) try mkdir objects/blake3 manually" && \
mkdir -p "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
ls -ld "/run/media/deck/20 TB/diagnosis_test/objects" "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
echo && echo "3) run runner and capture exit + stderr" && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  ; echo "exit_code=$?" && \
echo && echo "4) list output dir" && \
find "/run/media/deck/20 TB/diagnosis_test" -maxdepth 3 -type d -name blake3 -o -type f -name 'blake3_*.json' -o -type f -name 'blake3:*.json' | sed -n '1,200p'
1) root exists?
ls: cannot access '/run/media/deck/20 TB/diagnosis_test': No such file or directory
exit_code=2

4) list output dir
find: ‘/run/media/deck/20 TB/diagnosis_test’: No such file or directory
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1ec24581-8f35-43fb-9222-de9987b746ea`

/run/media/deck/20 TB/diagnosis_test/

---

## Source user message `90240444-bdb1-47c3-ab04-37871ea93fd8`

(deck@steamdeck aletheia-forensis)$ # 1) Verify the path exists NOW
ls -ld "/run/media/deck/20 TB/diagnosis_test" && echo "OK_EXISTS" || echo "MISSING"

# 2) If it exists, run the runner and show exit code
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
; echo "exit_code=$?"

# 3) If it exists, confirm output directory + files (filenames will use '_' not ':')
find "/run/media/deck/20 TB/diagnosis_test" -maxdepth 3 -type f -path "*/objects/blake3/*" \
  | sed -n '1,120p'
drwxrwxrwx 1 deck deck 262144 Feb  9 19:14 '/run/media/deck/20 TB/diagnosis_test'
OK_EXISTS
exit_code=0
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpyq7papki
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpmmk7ab5d
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmposu3grzq
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmp_probe_target.bin
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b4516672-caa4-40ba-bb67-dbc11b4061ae`

(deck@steamdeck aletheia-forensis)$ # A) Show what's actually in the output dir (and mtimes)
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && echo
stat -c '%y %n' "/run/media/deck/20 TB/diagnosis_test/objects/blake3/"* 2>/dev/null | sort

# B) Search for ANY quality outputs (underscore OR colon) anywhere under diagnosis_test
find "/run/media/deck/20 TB/diagnosis_test" -type f \( -name 'blake3:*.json' -o -name 'blake3_*.json' -o -name '*.json' \) \
  | sed -n '1,200p'

# C) Confirm which persist module file is being imported at runtime (THIS IS THE KEY)
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import inspect
import aletheia_forensis.quality.persist as p
print("persist_module_file:", inspect.getsourcefile(p))
print("persist_module_first_40_lines:")
src = inspect.getsource(p).splitlines()
for i, line in enumerate(src[:40], 1):
    print(f"{i:02d} {line}")
PY

# D) Make the runner tell us whether it found evidence objects and tried to persist
# (inspect the CLI runner to see what it loads and from where)
sed -n '1,260p' src/aletheia_forensis/runners/quality_snapshot.py
sed -n '260,520p' src/aletheia_forensis/runners/quality_snapshot.py
total 1.5M
drwxrwxrwx 1 deck deck 256K Feb  9 19:39 .
drwxrwxrwx 1 deck deck 256K Feb  9 19:14 ..
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpmmk7ab5d
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:15 tmposu3grzq
-rwxrwxrwx 1 deck deck    3 Feb  9 19:38 tmp_probe_target.bin
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpyq7papki

2026-02-09 19:14:01.000000000 -0700 /run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpyq7papki
2026-02-09 19:14:34.000000000 -0700 /run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpmmk7ab5d
2026-02-09 19:15:35.000000000 -0700 /run/media/deck/20 TB/diagnosis_test/objects/blake3/tmposu3grzq
2026-02-09 19:38:14.000000000 -0700 /run/media/deck/20 TB/diagnosis_test/objects/blake3/tmp_probe_target.bin
persist_module_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py
persist_module_first_40_lines:
01 from __future__ import annotations
02 
03 from dataclasses import asdict, is_dataclass
04 from pathlib import Path
05 import json
06 import os
07 import tempfile
08 from typing import Any
09 
10 
11 class QualityPersistenceError(RuntimeError):
12     """Base error for quality persistence failures."""
13 
14 
15 class QualityPersistenceSchemaError(QualityPersistenceError):
16     """Raised when a QualityObject fails schema/structural validation."""
17 
18 
19 class QualityPersistenceDeterminismError(QualityPersistenceError):
20     """Raised when deterministic ID recomputation does not match the object ID."""
21 
22 
23 class QualityPersistenceCollisionError(QualityPersistenceError):
24     """Raised when write-once storage encounters a differing-bytes collision."""
25 
26 
27 def _id_to_filename(snapshot_or_object_id: str) -> str:
28     # External filesystems (exFAT/NTFS-like) often disallow ':' in filenames.
29     # IDs remain unchanged inside the JSON; only the filename is encoded.
30     return snapshot_or_object_id.replace(":", "_")
31 
32 
33 def _canonical_json_bytes(obj: Any) -> bytes:
34     """
35     Canonical JSON bytes for persistence.
36 
37     Preference order:
38       1) obj.to_canonical_json() -> str
39       2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
40       3) dataclasses.asdict(obj)
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import inspect


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    CRITICAL: This runner stays permissive for dev harnesses/tests.
    It adapts to the current build_quality_object signature instead of enforcing
    a single strict input shape.

    - If build_quality_object only accepts (policy_snapshot, evidence_object) (legacy),
      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
    - If it requires the newer explicit-id/determinism args, we provide them from
      dict-like EvidenceObjects and dict-like PolicySnapshot records.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    sig = inspect.signature(build_quality_object)
    params = set(sig.parameters.keys())

    out: List[Path] = []

    for ev in evidence_objects:
        # Always pass the stable minimal args first.
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        # If the builder expects the new explicit fields, we must be able to derive them
        # from authoritative dict artifacts.
        needs_new = any(
            k in params
            for k in ("evidence_object_id", "evidence_snapshot_id", "policy_snapshot_id", "determinism_envelope")
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError("quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id")
            policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
            if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
                raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

            if not isinstance(ev, dict):
                raise ValueError("quality.build.build_quality_object requires dict evidence_object with ids")

            evidence_object_id = ev.get("evidence_object_id")
            evidence_snapshot_id = ev.get("evidence_snapshot_id")
            if not isinstance(evidence_object_id, str) or not evidence_object_id:
                raise ValueError("evidence_object missing/invalid 'evidence_object_id'")
            if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
                raise ValueError("evidence_object missing/invalid 'evidence_snapshot_id'")

            determinism_envelope: Dict[str, Any] = {
                "file_hash": ev.get("file_hash"),
                "extractor_binary_hash": ev.get("extractor_binary_hash"),
                "extractor_config_hash": ev.get("extractor_config_hash"),
                "schema_version": QUALITY_SCHEMA_VERSION,
                "policy_snapshot_id": policy_snapshot_id,
                "evidence_snapshot_id": evidence_snapshot_id,
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            }

            # Only provide kwargs that the builder actually accepts.
            if "evidence_object_id" in params:
                kwargs["evidence_object_id"] = evidence_object_id
            if "evidence_snapshot_id" in params:
                kwargs["evidence_snapshot_id"] = evidence_snapshot_id
            if "policy_snapshot_id" in params:
                kwargs["policy_snapshot_id"] = policy_snapshot_id
            if "determinism_envelope" in params:
                kwargs["determinism_envelope"] = determinism_envelope

        qo = build_quality_object(**kwargs)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `13dc412b-2c94-4805-8821-c11775419cba`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Persist into the EXTERNAL media root (the mount)
media_root = Path("/run/media/deck/20 TB/diagnosis_test")

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path   = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap   = json.loads(snap_path.read_text(encoding="utf-8"))

file_hashes = {f["file_id"] for f in snap["files"]}

objects_root = repo_root / "evidence_store/objects/blake3"
evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

print("matched_evidence_objects=", len(evidence_objects))

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print("persisted_quality_objects=", len(out_paths))
for p in out_paths:
    print(p)
PY

# confirm underscore filenames exist on the mount
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | sed -n '1,200p'
matched_evidence_objects= 3
persisted_quality_objects= 3
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
total 2.3M
drwxrwxrwx 1 deck deck 256K Feb 10 16:07 .
drwxrwxrwx 1 deck deck 256K Feb  9 19:14 ..
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpmmk7ab5d
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:15 tmposu3grzq
-rwxrwxrwx 1 deck deck    3 Feb  9 19:38 tmp_probe_target.bin
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpyq7papki
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `627ad777-a6f0-420e-a2fc-de4a88095f3d`

(deck@steamdeck aletheia-forensis)$ cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    CRITICAL: This runner stays permissive for dev harnesses/tests.
    It adapts to the current build_quality_object signature instead of enforcing
    a single strict input shape.

    - If build_quality_object only accepts (policy_snapshot, evidence_object) (legacy),
      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
    - If it requires the newer explicit-id/determinism args, we provide them from
      dict-like EvidenceObjects and dict-like PolicySnapshot records.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    sig = inspect.signature(build_quality_object)
    params = set(sig.parameters.keys())

    out: List[Path] = []

    for ev in evidence_objects:
        # Always pass the stable minimal args first.
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        # If the builder expects the new explicit fields, we must be able to derive them
        # from authoritative dict artifacts.
        needs_new = any(
            k in params
            for k in ("evidence_object_id", "evidence_snapshot_id", "policy_snapshot_id", "determinism_envelope")
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
            policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
            if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
                raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

            if not isinstance(ev, dict):
echo "snapshot_runner_tests_ok=1" -m pytest -q src/aletheia_forensis/tests/test_quality_snapshot_runner.py && \tted,
.                                                                                                            [100%]
snapshot_runner_tests_ok=1
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `81313e5f-287b-4ecf-86c0-9676d76d537b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/runners/quality_snapshot.py && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --print-paths \
; echo "exit_code=$?" && \
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | sed -n '1,200p'
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
exit_code=0
total 2.3M
drwxrwxrwx 1 deck deck 256K Feb 10 16:07 .
drwxrwxrwx 1 deck deck 256K Feb  9 19:14 ..
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
-rwxrwxrwx 1 deck deck 1.4K Feb 10 16:07 blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpmmk7ab5d
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:15 tmposu3grzq
-rwxrwxrwx 1 deck deck    3 Feb  9 19:38 tmp_probe_target.bin
-rwxrwxrwx 1 deck deck 1.1K Feb  9 19:14 tmpyq7papki
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3c2778d7-509d-4b3b-b311-125afd884f9f`

(deck@steamdeck aletheia-forensis)$ cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

for p in sorted(Path(".").glob("blake3_*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----", p.name)
    print("quality_object_id:", d.get("quality_object_id"))
    print("evidence_ids:", d.get("evidence_ids"))
    print("policy_snapshot_id:", d.get("policy_snapshot_id"))
    print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
    print("pq:", d.get("pq"), "ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
PY
---- blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
quality_object_id: blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385
evidence_ids: ['blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9']
policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
pq: UNKNOWN ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
---- blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
quality_object_id: blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7
evidence_ids: ['blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a']
policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
pq: UNKNOWN ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
---- blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
quality_object_id: blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12
evidence_ids: ['blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811']
policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
pq: UNKNOWN ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
(deck@steamdeck blake3)$ 

---

## Source user message `486c0124-7e6b-4898-8f65-1e79c1c84022`

(deck@steamdeck blake3)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m py_compile \
  src/aletheia_forensis/quality/persist.py \
  src/aletheia_forensis/runners/quality_snapshot.py && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_quality_persist.py \
  src/aletheia_forensis/tests/test_quality_snapshot_runner.py && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
.....                                                                                                        [100%]
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 


(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --print-paths
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3_0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
(deck@steamdeck aletheia-forensis)$ 


(deck@steamdeck aletheia-forensis)$ find "/run/media/deck/20 TB/diagnosis_test/objects/blake3" -maxdepth 1 -type f -name 'tmp*' -print -delete
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpyq7papki
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpmmk7ab5d
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmposu3grzq
/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmp_probe_target.bin
(deck@steamdeck aletheia-forensis)$ 
