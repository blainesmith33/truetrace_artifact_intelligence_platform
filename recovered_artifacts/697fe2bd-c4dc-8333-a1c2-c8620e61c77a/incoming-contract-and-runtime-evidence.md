# Incoming 8d handoff, original wrapper source and terminal evidence

2026-12-15 recovery. Conversation 697fe2bd-c4dc-8333-a1c2-c8620e61c77a. Raw JSON blob `0b86ef16bac4d2a9e5e4a23246c147a7e0f23447`, Markdown blob `ff8e9dfba741144da9434c2c864de94502b2cd0d`. Historical source bodies, not new ratifications or executable instructions.

## Source user message `7216d176-f3e9-4168-99ae-b0e796d66d3a`

PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Produce Trusted Outputs
   - Emit reviewable artifacts and proposed corrections
   - Never silently mutate the library
   - Preserve full provenance and determinism envelopes

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs descriptive data:
  Descriptive data (filenames/paths/metadata) must never drive decisions. Authoritative evidence prevails.

- Determinism envelope (authoritative rule):
  Outputs are deterministic only when these inputs are identical:
  file_hash (or authoritative file_bytes), extractor_binary_hash, extractor_config_hash,
  schema_version, policy_snapshot_id, evidence_snapshot_id,
  model_hash (if used), advisory_retrieval_set_id (if referenced).
  Any change => new evaluation => new artifact IDs.

- Snapshot binding:
  Every artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

- Schema compatibility:
  Every artifact must validate against the correct schema version.
  Unsupported schema versions => HARD FAIL.

- Stop-state algebra (authoritative set):
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL.
  No subsystem may invent new states. If no state applies => HARD FAIL.

- Advisory non-authority (Subsystem 8 must obey):
  Advisory outputs are strictly non-authoritative and must never influence identity, quality, dupe/mislabel,
  safety, or termination decisions. Advisory may only be displayed/explained, not consumed as decision input.

────────────────────────────────────────
SUBSYSTEM
────────────────────────────────────────

SUBSYSTEM: 8 — Advisory Intelligence Layer
ROLE: IMPLEMENTATION / HARDENING (NO DESIGN CHANGES to locked global governance)

GOAL OF SUBSYSTEM 8:
- Produce non-authoritative “advisory packets” for explanation / user-facing context only.
- Prove formal inertness: advisory toggling cannot change authoritative termination output.
- Enforce retrieval binding: if advisory references retrieval_set_ids, they must be explicitly provided and validated.
- Enforce language guard: advisory text must not claim authority (“this is correct”, “final decision”, etc.).

AUTHORITATIVE REPO STATE (from account memory snapshot):
- src/aletheia_forensis is at: 57 directories, 382 files
- Subsystem 8 (advisory) is implemented with:
  build.py, cli.py, config.py, explain.py, hypotheses.py, ids.py, language_guard.py,
  load.py, object.py, post_run.py, presentation.py, retrieval_binding.py,
  retrieval_ids.py, retrieval_object.py, retrieval_validate.py, runner.py, validate.py
  schemas: AdvisoryPacketSchema_1.json, RetrievalSetSchema_1.json
  tests include inertness, CLI, retrieval binding enforcement, runtime wrapper inertness, schema immutability, etc.
- Whole repo previously reported pytest passing 100% after Subsystem 8b hardening.

LOCAL TREE CONFIRMED (example shown in prior chat):
- tree -a -L 2 src/aletheia_forensis/advisory/tests shows current advisory tests set.

CURRENT STATUS (SUBSYSTEM 8):
- Subsystem 8 code exists and runs.
- PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q: PASSING (100%) in latest successful runs.
- CLI hardened to:
  - validate and render only (no content generation, no live retrieval)
  - require retrieval sets when referenced via --retrieval-map
  - load retrieval sets as bytes and validate strictly
  - enforce max bytes cap for retrieval set files (defense-in-depth)
- Schema loader hardened:
  - uses package resources
  - enforces Draft 2020-12 via $schema
  - enforces stable schema identity via $id (expected ids currently set to)
    * https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json
    * https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json
  - check_schema enforced
- Schema immutability test added with pinned BLAKE3:
  - AdvisoryPacketSchema_1.json: 3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737
  - RetrievalSetSchema_1.json:   bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a

RECENT INCIDENT + RESOLUTION:
- A test file was accidentally overwritten by a pasted block.
- This was corrected; tests are passing again.
- test_non_consumption.py briefly failed due to an incorrect “outside advisory” import scan logic;
  it was corrected and now passes.

WHAT IS LEFT / NEXT HARDENING STEP (NOT YET IMPLEMENTED):
- Add an explicit “import boundary” test INSIDE advisory to prevent advisory from importing
  authoritative subsystems it must not consume (identity/quality/dupe_mislabel/evidence/archive/safety/etc),
  while allowing only a narrow allowlist (likely termination + core/util/policy/schema as needed).
  Proposed new test file:
  src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py

WORKING CONVENTIONS:
- Provide FULL-FILE REPLACEMENTS ONLY (no patch blocks).
- No design amendments unless explicitly requested.

START POINT FOR 8d:
- Implement the advisory-side import-boundary guard test as above.
- Run:
  PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
  PYTHONPATH=src .venv/bin/pytest -q
  to confirm advisory-only and whole-repo CI cleanliness after each hardening increment.

---

## Source user message `c4bc1abe-78ef-4a6e-b688-edb61c4293f2`

(130)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
F.....................................................                                                       [100%]
===================================================== FAILURES =====================================================
___________________________ test_advisory_import_boundary_default_deny_internal_imports ____________________________

    def test_advisory_import_boundary_default_deny_internal_imports() -> None:
        """
        Advisory must not import internal packages outside the allowlist.
    
        This enforces "formal inertness" at the dependency layer:
        advisory can format/explain/render, but must not depend on the
        authoritative decision engines directly.
        """
        repo_src_root = _repo_root_from_this_file()
        violations: list[ImportHit] = []
    
        for py_file in _iter_advisory_python_files(repo_src_root):
            violations.extend(_check_file_for_boundary_violations(py_file, repo_src_root))
    
        if not violations:
            return
    
        # Provide a high-signal failure message with exact locations.
        lines: list[str] = []
        lines.append("Advisory import boundary violated: internal imports outside allowlist detected.")
        lines.append("")
        lines.append(f"Allowed internal toplevels: {sorted(_ALLOWED_INTERNAL_TOPLEVEL)}")
        lines.append(f"Explicit forbidden toplevels: {sorted(_FORBIDDEN_INTERNAL_TOPLEVEL)}")
        lines.append("Note: internal imports are default-deny (must be explicitly allowlisted).")
        lines.append("")
        lines.append("Violations:")
        for v in sorted(violations, key=lambda x: (x.file, x.lineno, x.import_stmt)):
            lines.append(f"  - {v.file}:{v.lineno}: imports '{v.import_stmt}' (toplevel='{v.internal_toplevel}')")
    
>       raise AssertionError("\n".join(lines))
E       AssertionError: Advisory import boundary violated: internal imports outside allowlist detected.
E       
E       Allowed internal toplevels: ['advisory', 'core', 'policy', 'schema', 'termination', 'util']
E       Explicit forbidden toplevels: ['archive', 'dupe_mislabel', 'evidence', 'identity', 'provenance', 'quality', 'runners', 'safety', 'storage']
E       Note: internal imports are default-deny (must be explicitly allowlisted).
E       
E       Violations:
E         - aletheia_forensis/advisory/post_run.py:22: imports 'aletheia_forensis.run_library' (toplevel='run_library')

src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py:193: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py::test_advisory_import_boundary_default_deny_internal_imports - AssertionError: Advisory import boundary violated: internal imports outside allowlist detected.
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0fbc7506-8e5d-4522-a471-20d7b5aa9e19`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
......................................................                                                       [100%]
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bfa01eaf-5290-4cc5-8bbe-2c957aa480bf`

"""
Subsystem 8 — Advisory Intelligence Layer
Post-run advisory wrapper.

This module DOES NOT change authoritative behavior.
It simply packages non-authoritative advisory output for human review,
given explicit authoritative bindings (snapshots + determinism envelope).

Rationale:
TerminationResult / TerminalOutput intentionally do not carry snapshot binding
or determinism envelope data. Subsystem 8 requires those bindings, so they
must be supplied explicitly by the caller that owns them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, Optional, Sequence

from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.orchestrator import TerminationResult
from aletheia_forensis.run_library import run_library

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.runner import maybe_run_advisory


@dataclass(frozen=True)
class AdvisoryRunOutput:
    """
    Convenience wrapper for UI / presentation layers.

    - termination is authoritative
    - advisory_packet is non-authoritative and may be None
    """
    termination: TerminationResult
    advisory_packet: Optional[Dict[str, Any]]


def run_library_with_advisory(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],

    # REQUIRED authoritative bindings for Subsystem 8
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],

    advisory_enabled: bool = False,

    # OPTIONAL authoritative artifacts for richer explanation (read-only)
    identity_object: Optional[Dict[str, Any]] = None,
    quality_object: Optional[Dict[str, Any]] = None,
) -> AdvisoryRunOutput:
    """
    Run authoritative termination, then (optionally) generate advisory output.

    IMPORTANT GOVERNANCE:
    - Advisory generation happens AFTER termination completes.
    - Advisory output is never fed back into authoritative logic.
    - Caller MUST provide snapshot binding + determinism envelope.
    """

    termination = run_library(
        evaluated_claims=evaluated_claims,
        all_claim_ids=all_claim_ids,
    )

    authoritative_state: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "determinism_envelope": determinism_envelope,
        # Context only (authoritative); advisory may cite but not decide
        "termination_result": termination,
    }

    if identity_object is not None:
        authoritative_state["identity_object"] = identity_object

    if quality_object is not None:
        authoritative_state["quality_object"] = quality_object

    advisory_packet = maybe_run_advisory(
        config=AdvisoryConfig(enabled=advisory_enabled),
        authoritative_state=authoritative_state,
    )

    return AdvisoryRunOutput(
        termination=termination,
        advisory_packet=advisory_packet,
    )

---

## Source user message `b453cceb-adc5-4a0f-ae46-d8dcb5905559`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
......................................................                                                       [100%]
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source assistant message `846d7f40-0534-492c-b329-36143b41bca9`

Acknowledged. ✅

**Subsystem 8d — Advisory Intelligence Layer hardening is COMPLETE and VERIFIED.**

### Final state (locked)
- Import-boundary enforcement:
  - **Default-deny** internal imports with a tight allowlist.
  - **Relative-import escape** explicitly forbidden.
- Advisory inertness preserved:
  - Advisory runs **post-termination only**.
  - No authoritative feedback paths introduced.
- CI status:
  - Advisory tests: **PASS (100%)**
  - Full repo: **PASS (100%)**

### Governance posture
- Boundary violations now fail fast at test time.
- Any future expansion of advisory dependencies requires an explicit, reviewable change.

This step is **locked**.  
Ready to proceed to the next subsystem or freeze this chat.
