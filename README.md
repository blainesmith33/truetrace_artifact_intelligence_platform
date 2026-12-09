# TrueTrace

## Artifact Intelligence Platform

**TrueTrace is an evidence-governed platform for identifying, examining, comparing, verifying, and managing artifacts.** It is designed to determine what an artifact actually is, establish where it came from, evaluate its integrity and quality, discover its relationships to other artifacts, and recommend controlled actions without concealing uncertainty or removing human authority.

TrueTrace treats every conclusion as a claim that must be supported by observable evidence. Descriptive labels, filenames, metadata, and AI-generated interpretations may contribute context, but they cannot silently replace verified facts.

The platform began with the practical problem of analyzing a large digital movie library: identifying mislabeled files, distinguishing separate cuts, detecting duplicates, comparing versions, and producing safe correction plans. Its architecture is now being generalized for a much broader range of artifacts.

> **Repository availability (2026-12-08):** The canonical GitHub repository currently contains documentation only; the historical media implementation described below is not yet tracked here.

## Why TrueTrace exists

Most software trusts the description attached to an object. TrueTrace examines the object itself.

A filename may be wrong. Metadata may be incomplete. Two differently named files may contain the same material. Two apparently identical objects may have different origins, quality, or meaning. Automated systems can make these problems worse when they convert incomplete information into confident conclusions.

TrueTrace is built around a different standard:

- Evidence outranks labels.
- Provenance is preserved.
- Conclusions remain traceable to their supporting observations.
- Identical evidence and policy should produce identical authoritative results.
- Missing or conflicting evidence produces an explicit unresolved state, not a guess.
- Analysis is read-only by default.
- Corrective or transformative actions require explicit human authorization.
- Advisory AI may assist interpretation, but it cannot rewrite evidence or authorize action.

## What the platform does

TrueTrace is intended to support the complete governed lifecycle of artifact intelligence.

### Identify

Determine what an artifact is using its observable contents, structure, context, and provenance—not merely its name or description.

### Verify

Evaluate integrity, completeness, internal consistency, tool readability, and agreement between the artifact and its descriptive claims.

### Compare

Establish meaningful relationships between artifacts, including exact duplication, content equivalence, alternate versions, derivation, replacement, and legitimate distinction.

### Assess

Evaluate measurable characteristics such as quality, condition, completeness, authenticity signals, and fitness for a defined purpose. Every assessment remains bound to the evidence and policy that produced it.

### Trace

Record where evidence came from, how conclusions were reached, which tools and policies were used, and how artifacts relate to one another.

### Recommend

Generate reviewable findings, correction plans, archive decisions, and processing proposals while preserving ambiguity and separating recommendations from authorization.

### Control

Apply approved actions through explicit capability boundaries, dry runs, reproducible plans, audit records, and reversible operations wherever possible.

## Governed processing model

```mermaid
flowchart TD
    A["Artifact intake"] --> B["Evidence collection"]
    B --> C["Identity and provenance"]
    C --> D["Integrity, quality, and relationships"]
    D --> E{"Evidence sufficient?"}
    E -->|No| F["Unresolved or governed stop"]
    E -->|Yes| G["Reviewable action plan"]
    G --> H["Human authorization"]
    H --> I["Controlled execution and audit"]
```

This separation is deliberate. Observation, interpretation, recommendation, authorization, and execution are different responsibilities and should not collapse into one opaque automated step.

## Core platform concepts

TrueTrace uses versioned, immutable or append-only records to make its reasoning inspectable and reproducible. The core model includes:

| Concept | Responsibility |
| --- | --- |
| Evidence record | Captures observations, hashes, probe results, provenance, tool versions, and evidence failures. |
| Policy snapshot | Freezes the rules, thresholds, and decision boundaries used for an analysis. |
| Identity record | Represents the artifact identity supported by the available evidence. |
| Provenance record | Describes origin, custody, derivation, and evidentiary lineage. |
| Quality assessment | Records measurable characteristics and the evidence supporting an evaluation. |
| Relationship record | Describes duplication, equivalence, versioning, derivation, or other artifact relationships. |
| Comparison result | Explains why artifacts rank differently or why the evidence cannot distinguish them. |
| Advisory packet | Contains non-authoritative AI or retrieval assistance that cannot modify forensic facts. |
| Action plan | Proposes corrections or processing without granting permission to execute them. |
| Approval record | Captures explicit human authorization separately from the proposal. |
| Termination result | Records the exact successful, unresolved, refused, or failed outcome of a run. |
| Audit record | Preserves what occurred, why it occurred, and which authority permitted it. |

## Artifact domains

The platform is designed to support domain-specific analyzers rather than forcing every artifact through one universal heuristic. Potential domains include:

- Video, audio, and image files
- Documents and institutional records
- Source archives and software packages
- Datasets and model artifacts
- Disk images, backups, and preserved systems
- Digital evidence and investigation exports
- Scans, measurements, and digital representations of physical objects
- Other artifacts that can be evaluated through structured evidence

Each domain can define its own evidence collectors, identity rules, comparison policies, quality measures, and authorized actions while retaining the same governance and audit model.

## First reference implementation: digital media

The first substantial TrueTrace implementation focuses on movie and digital-media libraries. Its intended capabilities include:

- Cryptographic and content-aware fingerprinting
- Container, stream, runtime, and track inspection
- Movie and edition identification
- Separation of theatrical, extended, director's, and alternate cuts
- Exact-duplicate and content-equivalent detection
- Objective version and playback-quality comparison
- Mislabel and organizational-error detection
- Canonical archive naming and presentation
- Dry-run correction planning
- Explicit handling of unreadable, incomplete, contradictory, or unresolved evidence
- Human-approved corrective action

This reference domain proves the platform model against a difficult real-world problem while providing the foundation for additional artifact types.

## Authoritative analysis and advisory intelligence

TrueTrace distinguishes deterministic analysis from advisory intelligence.

The authoritative layer is responsible for evidence, identity, integrity, comparison, policy evaluation, approval boundaries, and termination. The advisory layer may retrieve context, explain findings, suggest interpretations, and help an operator review unresolved material.

Advisory intelligence cannot:

- Alter collected evidence
- Override deterministic identity or comparison results
- Conceal contradictions or stop conditions
- Approve a correction or transformation
- Change an authoritative result

This makes AI useful without allowing it to become an untraceable source of truth.

## Project status

TrueTrace is under active development. The project is more mature than a concept, but the generalized platform is not yet a finished product.

| Area | Current state |
| --- | --- |
| Governance model and system architecture | Mature and extensively defined |
| Artifact contracts and deterministic result model | Mature in the initial implementation |
| Media evidence, identity, quality, and duplicate analysis | Substantially implemented and historically tested |
| Safety, dry-run, approval, termination, and archive layers | Substantially implemented in the initial domain |
| Canonical TrueTrace repository consolidation | In progress |
| Generalized multi-domain artifact model | In design and refactoring |
| Operator workflow and end-to-end orchestration | Partially implemented; requires verification and hardening |
| Advisory AI and retrieval integration | Foundational boundaries implemented; broader integration in progress |
| Web interface | Planned; not yet verified as a complete implementation |
| Controlled editing and artifact transformation | Governed contracts defined; implementation incomplete |
| Production-scale validation and deployment packaging | Pending |

Until the existing implementation has been consolidated and reverified in this repository, historical completion claims should be treated as project checkpoints rather than guarantees about the current branch.

## Development priorities

The immediate priorities are:

1. Consolidate the existing implementation into this canonical repository.
2. Re-run and document the complete automated test suite.
3. Preserve the mature media implementation as the first domain module.
4. Separate domain-specific media concepts from reusable artifact contracts.
5. Complete the governed operator workflow from intake through approved action.
6. Validate the system against a full real-world artifact collection.
7. Build a local interface for evidence review, unresolved items, plans, approvals, and audit results.
8. Add new artifact domains without weakening deterministic behavior or human authority.

## Design principles

Contributions and implementation decisions should preserve the following boundaries:

1. **Evidence before conclusion** — every authoritative claim must identify its supporting observations.
2. **Determinism before convenience** — repeatable reasoning is more important than opaque automation.
3. **Uncertainty must remain visible** — ambiguity is a valid result and must never be silently converted into certainty.
4. **Provenance must survive processing** — derived artifacts and conclusions must remain connected to their origins.
5. **Advice is not authority** — AI and external sources may assist, but cannot overwrite local evidence or policy.
6. **Plans are not permission** — recommendation, approval, and execution remain separate stages.
7. **Originals are preserved** — corrective and transformative workflows should protect canonical source artifacts.
8. **Every run must terminate explicitly** — success, refusal, unresolved evidence, policy conflict, and failure are all first-class outcomes.
9. **Components must remain inspectable and replaceable** — no tool or model should become an unchallengeable authority.
10. **Human authority remains final** — the system exists to strengthen informed human control, not bypass it.

## Repository availability

Source layout, development setup, test commands, contribution guidance, and licensing information will be added as the canonical implementation is consolidated into this repository. No installation or production-use instructions are published yet because the current repository state is not a verified release.

---

**TrueTrace** is being built to make artifact analysis explainable, reproducible, and governable—from the first observation to the final authorized action.
