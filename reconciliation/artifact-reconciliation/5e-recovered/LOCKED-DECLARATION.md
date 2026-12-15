🔒 LOCKED DECLARATION — Aletheia Forensis
────────────────────────────────────────

PROJECT
Aletheia Forensis — The Reel Forensics Engine

STATUS
CORE FORENSIC SYSTEM: LOCKED

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
SCOPE OF LOCK
────────────────────────────────────────

The following are hereby declared COMPLETE, VERIFIED, and LOCKED:

- Core system architecture
- Governance model
- Determinism envelope
- Evidence hierarchy
- Stop-state algebra
- Schema definitions and versions
- Safety model (plans, dry-runs, approvals, halts, rejections)
- Identity, quality, duplicate, and mislabel logic
- Advisory vs authoritative separation
- Test coverage and invariant enforcement

All subsystems 1–5 (including 5e) are complete and passing
with full repository test coverage.

────────────────────────────────────────
WHAT “LOCKED” MEANS
────────────────────────────────────────

LOCKED means:

- No redesign of core logic
- No schema changes
- No new stop-states
- No weakening of determinism guarantees
- No relaxation of safety or validation rules
- No re-interpretation of authority boundaries

Any change that alters:
- truth determination
- quality ranking semantics
- safety guarantees
- determinism behavior
- schema meaning

is **OUT OF SCOPE** and **DISALLOWED** unless explicitly
authorized as a governance amendment.

────────────────────────────────────────
ALLOWED FUTURE WORK
────────────────────────────────────────

The following are explicitly allowed and encouraged:

- Runners and orchestration layers
- User interfaces (CLI, TUI, GUI, web)
- Reporting and visualization
- Archive materialization
- Performance optimization (without semantic change)
- New extractors or inputs (must conform to existing schemas)
- Documentation and examples
- Integration with external systems

All such work MUST:
- Treat this core as authoritative
- Consume outputs, not reinterpret them
- Respect all existing invariants

────────────────────────────────────────
GOVERNANCE OVERRIDE
────────────────────────────────────────

Any proposal to modify LOCKED components must:

1. Be explicitly labeled as a GOVERNANCE AMENDMENT
2. State the exact invariant being changed
3. Justify why correctness, safety, or determinism is improved
4. Be reviewed as a breaking change

Absent such an amendment, LOCKED means FINAL.

────────────────────────────────────────
FINAL STATEMENT
────────────────────────────────────────

Aletheia Forensis is now a complete, deterministic,
forensic-quality system for establishing truth
in a personal movie library.

It explains.
It proves.
It proposes.
It never guesses.
It never acts silently.

This core is CLOSED.

────────────────────────────────────────
