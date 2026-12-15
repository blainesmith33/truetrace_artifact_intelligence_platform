# Subsystem 10a — historical design requirements

Status: recovered requirements; NOT a locked specification. No implementation or technology selection authorized by this document.

Source: TrueTrace/10a. Web UX Shell & Local AI Interface_697ff4cb-2204-832e-b2b8-22aef4ef40b6.md, initial user handoff, sections SUBSYSTEM 10 GOAL through WHAT MUST BE LOCKED IN 10a.

## Scope and authority
Local web shell for inspecting persisted forensic artifacts, explicit logged run triggering, and advisory-only local AI explanations. No authoritative artifact creation or modification by the shell, no identity/quality/stop-state changes, no filesystem mutations. Descriptive metadata is not authoritative.

## Required specification sections
1. UX views: Runs, Library, Titles, Conflicts, Quality compare, Archive catalog, Unresolved list, Evidence drilldown.
2. Data contract: schemas read, artifact locations, displayed fields.
3. Run triggering: exact entrypoint/API, permitted inputs, logging.
4. Advisory integration: Subsystem 8 invocation, non-authoritative labels, conflict presentation.
5. Security: local-only binding defaults, authentication and threat assumptions.
6. Determinism: envelope fields and evidence/policy snapshot IDs per artifact.

## Unresolved technology options
FastAPI with React/Vite or server-rendered UI; Streamlit; Open WebUI for separate advisory chat. No final selection recorded.

## Reconciliation
Filename search of current non-export, non-recovery GitHub tree returned 0 candidate paths: none. This is not a semantic search or proof of absence. The source conversation ends before the requested locked specification is drafted. This reconstruction preserves known requirements without inventing decisions.
