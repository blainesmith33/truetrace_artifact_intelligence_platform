## Assistant

Below is a **clean, authoritative copy/paste starter block** for **Subsystem 8**.  
It is aligned with the locked Project Charter, preserves determinism, and prevents advisory drift.

You can paste this verbatim as the opening message of the new chat.

---

# SUBSYSTEM 8: Advisory Intelligence Layer (RAG / LoRA)

## PURPOSE

The Advisory Intelligence Layer provides **non-authoritative intelligence assistance** to Aletheia Forensis.

Its purpose is to:

- retrieve relevant supporting information (RAG),
- recall prior project artifacts, reports, and decisions,
- suggest hypotheses, explanations, or next evidence to collect,
- draft human-readable summaries and explanations **based strictly on authoritative upstream outputs**.

This subsystem exists to **assist human understanding and review**, not to establish truth.

---

## AUTHORITY & SAFETY BOUNDARIES (NON-NEGOTIABLE)

This subsystem is **STRICTLY ADVISORY**.

It MUST NEVER:

- establish truth,
- override or reinterpret local authoritative evidence,
- decide identity, duplication, or quality,
- rank versions,
- force conclusions under uncertainty,
- execute actions,
- bypass Safety, Dry-Run, or Human Approval rules.

All outputs from this subsystem are:

- non-authoritative,
- explicitly labeled as advisory,
- source-cited and auditable,
- inert unless explicitly approved through Subsystem 5 (Safety & Human Approval).

When advisory output conflicts with authoritative local evidence:
- **local evidence always wins**,
- the conflict must be recorded,
- the advisory output must halt and defer.

---

## POSITION IN SYSTEM PIPELINE

This subsystem operates **after** or **alongside** authoritative subsystems, but never upstream of them.

It may consume outputs from:

- Subsystem 1: Evidence & Fingerprinting Engine
- Subsystem 2: Identity Resolution & Cut Logic
- Subsystem 3: Quality Assessment (PQ / EC)
- Subsystem 4: Duplicate & Mislabel Detection
- Subsystem 6: Archive & Catalog Generator

It may NOT modify or replace those outputs.

---

## CORE CAPABILITIES

### A) Retrieval-Augmented Generation (RAG)

RAG may be used for:

- **Descriptive catalog enrichment** (AFTER identity is resolved):
  - cast, crew, synopsis, genres, ratings, external IDs
- **Disambiguation support** (advisory only):
  - same-title collisions
  - same-year releases
  - known cuts / editions lists
- **Project memory retrieval**:
  - prior QC reports
  - past decisions
  - known problematic titles
  - user-authored notes

RAG MUST NOT be used for:

- deciding identity,
- deduplication decisions,
- quality ranking,
- forcing resolution under uncertainty.

All retrieved sources must be cached and recorded.

Each retrieval MUST include:
- source identifier,
- retrieval timestamp,
- excerpt hash,
- relevance rationale.

Outputs must be reproducible from the cached retrieval set.

---

### B) Advisory Hypothesis Generation

The subsystem may propose:

- candidate identity matches (non-binding),
- possible cuts / editions (non-binding),
- explanations for

