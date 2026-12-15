# Original user terminal evidence and scan entrypoint discovery

Recovery date 2026-12-15. Conversation 697fec86-4854-8327-a849-cd8f77356e01. Markdown blob `e855c52a4e9edeebd7b69df18157fa7699333962`, raw JSON blob `905c7c4f6c18999e7d55ab929b40a1ebfaaaab78`. Source messages preserved as historical evidence; no new authorization or execution.

## Source user message `9a7a57af-84fa-4d53-8155-916d9e07633f`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src pytest -q
bash: pytest: command not found
(127)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `78940d5c-519e-4f11-b635-54f54518a92f`

(127)(deck@steamdeck aletheia-forensis)$ python3 -m pip install pytest
/usr/bin/python3: No module named pip
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9f777e92-2a7a-4c4b-bc39-66690e7a5f41`

what are you doing? this was working last night. do I need to be in the environment or something

---

## Source user message `a7ac1181-ce75-47f1-9a8c-6eed8211c44d`

(1)(deck@steamdeck aletheia-forensis)$ ls -la .venv
total 28
drwxr-xr-x 5 deck deck 4096 Jan 26 17:55 .
drwxr-xr-x 9 deck deck 4096 Jan 27 16:58 ..
drwxr-xr-x 2 deck deck 4096 Jan 31 08:53 bin
-rw-r--r-- 1 deck deck   69 Jan 26 17:55 .gitignore
drwxr-xr-x 3 deck deck 4096 Jan 26 17:55 include
drwxr-xr-x 3 deck deck 4096 Jan 26 17:55 lib
lrwxrwxrwx 1 deck deck    3 Jan 26 17:55 lib64 -> lib
-rw-r--r-- 1 deck deck  198 Jan 26 17:55 pyvenv.cfg
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `86614cc0-14d5-4b5d-bdee-8508a0f4c6bf`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src pytest -q
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1d4d6e97-0450-4e34-87b8-cfc04dae8646`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python -m aletheia_forensis.run_library --help
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2988e45e-4434-462e-8a32-9b3f1e050c93`

(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python -m aletheia_forensis.run_library --help
(deck@steamdeck aletheia-forensis)$ 
bash: syntax error near unexpected token `$'
bash: syntax error near unexpected token `$'
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `94edda84-b6c6-4cd2-830b-f428a10bce50`

(2)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src python run_library.py --help
python: can't open file '/home/deck/ai-computer-diagnostician/aletheia-forensis/run_library.py': [Errno 2] No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2fa86207-dd9a-4354-ac49-b8cb3e192c05`

this is where the file lives.

/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/

---

## Source user message `7466de03-48f2-4cf1-8cfe-6cb0c79eae19`

(2)(deck@steamdeck aletheia-forensis)$ sed -n '1,200p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e95261b6-71e5-40c8-9f41-06aee2d862fa`

(deck@steamdeck aletheia-forensis)$ (2)(deck@steamdeck aletheia-forensis)$ sed -n '1,200p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
(deck@steamdeck aletheia-forensis)$ 
bash: syntax error near unexpected token `('
bash: $'\nAletheia Forensis — Authoritative Runtime Entry Point\n\nThis module is the ONLY supported execution entry point for the system.\n\nRules enforced:\n- No runner may return results directly\n- All execution paths MUST terminate through Subsystem 6\n- Exactly one TerminalOutput is always produced\n- Bypass attempts HARD FAIL\n': command not found
bash: from: command not found
bash: syntax error near unexpected token `('
bash: orchestrate_termination,: command not found
bash: TerminationResult,: command not found
bash: TerminationOrchestrationError,: command not found
bash: syntax error near unexpected token `)'
bash: from: command not found
bash: syntax error near unexpected token `('
bash: $'\n    Raised when runtime execution violates termination governance.\n    ': command not found
bash: pass: command not found
bash: syntax error near unexpected token `('
bash: *,: command not found
bash: evaluated_claims:: command not found
bash: all_claim_ids:: command not found
bash: syntax error near unexpected token `)'
bash: $'\n    Execute the Aletheia Forensis runtime and FORCE termination.\n\n    This function is intentionally narrow:\n    - It accepts evaluated claims only\n    - It always returns a TerminationResult\n    - It is not permitted to return intermediate data\n\n    Any attempt to bypass termination is illegal.\n    ': command not found
bash: syntax error near unexpected token `if'
bash: syntax error near unexpected token `('
bash: run_library received non-Claim object: command not found
bash: syntax error near unexpected token `)'
bash: try:: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `)'
bash: except: command not found
bash: syntax error near unexpected token `('
bash: fTermination orchestration failed: {e}: command not found
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `$'
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d07062df-56ed-4647-b4df-15e7a177911d`

(deck@steamdeck aletheia-forensis)$ sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
# src/aletheia_forensis/dev_smoke.py

from __future__ import annotations

from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # 1) PolicySnapshot (idempotent)
    policy_obj = {
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": "smoke test",
    }
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj=policy_obj,
    )

    # 2) EvidenceSnapshot (minimal, no probes)
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "smoke",
        "extractor_binary_hash": "blake3:" + ("1" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + ("2" * 64),
    }
    file_id = "blake3:" + ("3" * 64)
    files = [(file_id, 0)]

    snap1 = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )
    snap2 = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )
    assert snap1["evidence_snapshot_id"] == snap2["evidence_snapshot_id"]

    # 3) EvidenceObject (header-only, immutable persistence)
    ev_obj = EvidenceObject.build(
        evidence_snapshot_id=snap1["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        file_hash=file_id,
        extractor_binary_hash=extractor["extractor_binary_hash"],
        extractor_config_hash=extractor["extractor_config_hash"],
        file_size=0,
    )
    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
    assert p1 == p2

    # 4) EvidenceGap (HALT_STRUCTURAL, immutable persistence)
    gap = EvidenceGap.build(
        evidence_snapshot_id=snap1["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        reason="smoke: deliberate gap example",
    )
    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
    assert g1 == g2

    print("SMOKE_OK")
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap1["evidence_snapshot_id"])
    print("evidence_object_id:", ev_obj.evidence_object_id)
    print("gap_id:", gap.gap_id)
    print("evidence_object_path:", p1)
    print("evidence_gap_path:", g1)


if __name__ == "__main__":
    main()
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6a39ccc8-1834-4f8d-93aa-b29d3d173456`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src rg -n "os\.walk\(|Path\(|pathlib\.Path|rglob\(|glob\(|iterdir\(|walk\(|scan|library_root|input_dir|media_dir|movies_test" src/aletheia_forensis -S
src/aletheia_forensis/dev_smoke.py
15:    project_root = Path(__file__).resolve().parents[2]

src/aletheia_forensis/quality/persist.py
151:        tmp_path = Path(tf.name)

src/aletheia_forensis/ids/primitives.py
140:    for dirpath, dirnames, filenames in os.walk(root):
144:            p = Path(dirpath) / fn

src/aletheia_forensis/tests/test_identity_object_schema.py
10:    base = Path(__file__).resolve().parents[1] / "schema" / "schemas"

src/aletheia_forensis/operator/tests/test_operator_import_boundary.py
14:    base = pathlib.Path(__file__).resolve().parents[1]  # operator/
15:    for p in base.rglob("*.py"):
16:        # allow tests to use pathlib for scanning themselves
25:        for node in ast.walk(tree):

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
30:        root = Path(td) / "evidence_store"
50:        root = Path(td) / "evidence_store"

src/aletheia_forensis/tests/test_cut_descriptor_schema.py
10:    base = Path(__file__).resolve().parents[1] / "schema" / "schemas"

src/aletheia_forensis/tests/test_policy_snapshot_store.py
12:        root = Path(td) / "config"
38:        root = Path(td) / "config"
66:        root = Path(td) / "config"

src/aletheia_forensis/core/constants.py
3:PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

src/aletheia_forensis/tests/test_dev_smoke_subsystem1.py
9:    project_root = Path(__file__).resolve().parents[3]

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
23:        root = Path(td) / "evidence_store"

src/aletheia_forensis/storage/atomic.py
17:        tmp_path = Path(tmp.name)
36:        tmp_path = Path(tmp.name)

src/aletheia_forensis/toolchain/persist.py
52:    out_dir = Path(root_evidence_dir) / "objects" / "blake3"

src/aletheia_forensis/safety/validate.py
22:_SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"

src/aletheia_forensis/toolchain/validate.py
33:    here = Path(__file__).resolve().parent

src/aletheia_forensis/advisory/validate.py
222:    def walk(obj: Any) -> Iterable[str]:
226:                yield from walk(v)
229:                yield from walk(item)
231:    for field_name in walk(packet):

src/aletheia_forensis/advisory/tests/test_advisory_validation.py
99:    redundant forbidden-field scanner could trigger.

src/aletheia_forensis/advisory/tests/test_non_consumption.py
5:This is a structural enforcement test: it scans the aletheia_forensis source tree
46:    return Path(__file__).resolve().parents[2]
50:    for p in root.rglob("*.py"):

src/aletheia_forensis/advisory/tests/test_import_boundary.py
26:    return Path(__file__).resolve().parents[5]
38:    for p in root.rglob("*.py"):
53:def _scan_forbidden_imports(py_path: Path) -> List[Tuple[int, str]]:
67:    for node in ast.walk(tree):
106:        findings = _scan_forbidden_imports(py_path)

src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py
80:    p = Path(__file__).resolve()
101:    for path in advisory_root.rglob("*.py"):
163:    for node in ast.walk(tree):
(deck@steamdeck aletheia-forensis)$ 
