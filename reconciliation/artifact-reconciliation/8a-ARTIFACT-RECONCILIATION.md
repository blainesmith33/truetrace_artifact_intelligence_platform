# Subsystem 8a — Advisory Intelligence Layer (RAG / LoRA)
## Artifact-Level Reconciliation Record

Review date: 2026-12-14  
Conversation ID: 69754a0c-53b8-8333-b60f-6db5bb1f0f5f  
Source Markdown: TrueTrace/8a_ Advisory Intelligence Layer (local AI intelligence layer)_69754a0c-53b8-8333-b60f-6db5bb1f0f5f.md  
Source Markdown blob: 2283c796914d2da0f3e5ba635db32c0b87086447  
Matching raw JSON: TrueTrace/8a_ Advisory Intelligence Layer (local AI intelligence layer)_69754a0c-53b8-8333-b60f-6db5bb1f0f5f.raw.json  
Raw JSON blob: 636de4bec69cc4fa8955d564c790a0771433060b

## 1. Source review and scope

- The active-branch Markdown was read sequentially through the final handoff, freeze confirmation and tree-state discussion.
- The matching raw JSON exists; conversation ID, current_node and source header were checked.
- Full raw mapping/alternate-branch reconciliation and attachment reconciliation were not performed.
- The user explicitly kept this chat open for additional hardening after an earlier assistant claimed conceptual completeness. The chat then completed six hardening steps and produced a full 8b handoff.
- The chat is design/specification only. No advisory source code, JSON schemas, validators, RetrievalSet cache, memory store, LoRA training pipeline, CI, or runtime hooks were created.
- The user-supplied tree at the end remained the 51-directory/328-file Aletheia Forensis tree, with no advisory module or advisory schemas. The assistant stated that no tree change was expected because implementation was deferred to 8b.

## 2. Recovered standalone design artifacts

Seven assistant-issued design/hardening blocks were extracted verbatim into reconciliation/artifact-reconciliation/8a-recovered/:
1. Advisory Non-Authority Leakage Matrix (LOCKED)
2. AdvisoryPacket Structural Invariants (LOCKED)
3. Advisory Validator & Failure-Mode Taxonomy (LOCKED)
4. Formal Inertness Proof Hooks (LOCKED)
5. Cross-Subsystem Interface Contracts (Advisory Isolation) (LOCKED)
6. External Audit Mapping & Threat-Model Traceability (LOCKED)
7. Subsystem 8b Handoff as Issued

Index: reconciliation/artifact-reconciliation/8a-recovered/INDEX.md

The original conversation also contains:
- initial Subsystem 8 design/specification;
- AdvisoryPacket v1.0 patch;
- RetrievalSet caching requirements;
- Conflict Annotation Rule;
- Advisory Containment for Quality;
- NO RAW LOGS AS AUTHORITY;
- Schema Compatibility & Version Enforcement;
- STOP-STATE ALGEBRA;
- Evidence Snapshot Binding;
- Advisory Non-Authority;
- Determinism Envelope & Reproducibility;
- Authoritative vs Descriptive Data;
- Subsystem 5 Advisory Output Non-Authority addendum;
- the final full 8b handoff.

All are historical design text. No executable enforcement is present in 8a.

## 3. Design content recovered

### 3.1 Purpose and authority boundary
Subsystem 8 is an advisory-only RAG/LoRA layer. It may retrieve context, recall prior project artifacts, propose hypotheses, suggest evidence probes, and draft human-readable explanations. It must not establish truth, resolve identity, determine duplication, rank quality, override conflicts, advance stop-states, execute actions, or bypass Subsystem 5.

### 3.2 AdvisoryPacket v1.0
All user-facing advisory output is intended to be packaged as AdvisoryPacket v1.0, with a fixed non-authoritative banner, snapshot bindings, determinism envelope, retrieval set references, stop-state, and classified sections/claims.

### 3.3 RetrievalSet v1.0
Every RAG operation must create an immutable, cached RetrievalSet with retrieval_set_id, timestamp, query fingerprint, source identifiers/types/versions, excerpt hashes/lengths and relevance rationale. Advisory outputs must reference cached RetrievalSets rather than live sources.

### 3.4 Quality containment
Subsystem 8 may summarize existing QualityObjects, explain a recorded WINNER only by citing Subsystem 3 objects and their evidence IDs, and suggest additional probes for UNKNOWN/INDISTINGUISHABLE. It must not generate PQ/EC, rerank, or dispute Subsystem 3.

### 3.5 Governance addenda
The conversation imports and applies raw-log non-authority, schema strictness/version enforcement, shared stop-state algebra, evidence snapshot binding, advisory non-authority, determinism envelope, authoritative/descriptive separation, and Subsystem 5 supremacy.

### 3.6 Six hardening steps
- Step 1: Advisory Non-Authority Leakage Matrix across ten leakage surfaces.
- Step 2: AdvisoryPacket structural invariants and exact authority-relevant fields.
- Step 3: ordered validator topology and failure classes F1–F8.
- Step 4: inertness A/B proof hooks and F9.
- Step 5: explicit read-only interface allow-list/prohibited-interface list and F10.
- Step 6: threat-model mapping T1–T10 to rules, enforcement and audit artifacts.

## 4. Material contract conflicts and ambiguities

The assistant repeatedly declared “zero ambiguity”, “no remaining authority surfaces”, and “provably inert”. The transcript does not support those claims. The following unresolved issues are present in the design text itself.

### 4.1 AdvisoryPacket contract changed while retaining v1.0
The initial AdvisoryPacket patch required subsystem_version and dependency_snapshot. The later Step 2 exact field list instead requires schema_version, stop_state, evidence_snapshot_id, policy_snapshot_id and determinism_envelope, and omits subsystem_version/dependency_snapshot. The final 8b handoff uses the later field set. No explicit schema-version migration or supersession record explains this change under AdvisoryPacket v1.0.

### 4.2 “Only allowed output” vs RetrievalSet and failure records
The design says AdvisoryPacket is the only allowed output, but also requires separate RetrievalSet cache artifacts, conflict notices and canonical failure records. It does not explicitly distinguish user-facing advisory output from internal cache/audit artifacts. A precise artifact taxonomy is missing.

### 4.3 Approval state required, then forbidden
The original Output Contract G requires an approval_state of unapproved/approved/rejected. Step 2B later forbids any field named or semantically equivalent to approval. The final handoff omits approval_state. This is a direct contract change, not merely a clarification.

### 4.4 Evidence-only citations vs other authoritative object IDs
The NO RAW LOGS patch says persisted advisory outputs cite exclusively evidence_snapshot_id, policy_snapshot_id and EvidenceObjects by evidence_id. The same patch later permits supporting_references to contain quality_object_id, identity_object_id and duplicate_object_id. The distinction between evidence citations and authoritative-object references is not defined.

### 4.5 “Exactly these fields” vs unknown optional fields
Step 2B says the packet must contain exactly the listed authority-relevant fields, while also permitting unknown optional fields that are ignored. The intended boundary between exact required core fields and tolerated optional extensions should be stated explicitly.

### 4.6 Packet stop-state severity ordering is undefined
The packet stop_state must be greater than or equal to the most severe local_stop_state, but the shared seven-state algebra has no defined severity ordering or comparison function. A total or partial order and conflict precedence are not specified.

### 4.7 Conflict notice vs no-partial-output failure behavior
F6 requires emitting a conflict_notice only, while the general failure contract says persist no advisory output and emit one canonical failure record. Earlier patches require a conflict_notice section inside AdvisoryPacket. The design does not say whether a conflict notice is a minimal AdvisoryPacket, a separate audit artifact, or a failure record. No schema defines it.

### 4.8 Probe suggestions vs no executable intent
The base design explicitly permits suggestions for additional probes. Step 2 forbids executable intent, imperative grammar and action recommendations. No dedicated probe_suggestion section or structured, non-executable probe-reference schema is defined.

### 4.9 WINNER language vs forbidden authority language
Subsystem 8 may explain why a Subsystem 3 WINNER won and must preserve upstream labels such as WINNER/LOSER. Step 2 forbids terms such as winner, best, correct and final in advisory content. The permitted quoting/attribution exception for exact authoritative labels is not defined.

### 4.10 Free-form claims remain inside claim_text
The system prohibits free-form outputs but permits claim_text and uncertainty_notes as natural-language fields. The validator is expected to detect imperatives, implicit authority, causality, recommendations and semantic resolution claims, but no deterministic language grammar, classifier contract, false-positive policy or adversarial evaluation method is specified. JSON Schema alone cannot establish those semantic properties.

### 4.11 Confidence and uncertainty are underspecified
confidence_estimate and uncertainty_notes are required, but the confidence scale/range, calibration meaning, nullability, and restrictions against comparative use are not formally defined.

### 4.12 Retrieval cache cannot yet guarantee reproducibility
RetrievalSet records excerpt hashes and lengths but does not specify storage of the exact excerpt bytes or an immutable content-addressed cache/blob reference. A hash alone cannot reproduce the excerpt. Cache retention, source response snapshots, query parameters, canonical URL/source identity, and prompt-injection isolation are not specified.

### 4.13 External source poisoning is named but not mechanically contained
T6 includes external source poisoning, but no source trust registry, allow-list, publisher provenance, content sanitization, prompt-injection isolation, or source authenticity contract is defined.

### 4.14 Failure record has no schema
F1–F10 require one canonical failure record with failure_class, stop_state and audit payload, but no FailureRecord schema, identifier, snapshot binding, determinism envelope or persistence contract is provided.

### 4.15 Inertness is asserted, not proven
Step 4 defines A/B tests and CI proof hooks. No A/B harness, disable switch, dependency scan, consumer instrumentation, CI job or bit-identical diff report exists in 8a. A finite test harness is evidence for tested cases, not a formal proof of all possible non-interference.

### 4.16 Interface side-effect boundary is unclear
The interface list says all connections are read-only, no mutation and no side effects, while Subsystem 8 must write immutable RetrievalSet caches and append-only advisory memory. It is unclear whether the no-side-effect rule applies only to authoritative interfaces or also to Subsystem 8's own advisory stores.

### 4.17 LoRA governance is incomplete
The future LoRA scope limits training to user-approved local reports/rationales and public metadata, but does not define approval-record binding, dataset manifests/hashes, provenance, retention/deletion, model evaluation, rollback, or the exact model-hash determinism binding.

### 4.18 Failure class exhaustiveness evolved
Step 3 calls F1–F8 exhaustive. Steps 4 and 5 add F9 and F10. The final handoff says F1–F10, but the failure record schema and canonical audit code mapping remain absent.

### 4.19 Threat model is declared closed without a completeness method
T1–T10 are described as the canonical threat classes and anything else is out of scope. No threat-model review method or external security assessment supports the claim that these are exhaustive.

## 5. Handoff completeness defect

The final 8b handoff labels its Project Charter section “AUTHORITATIVE — VERBATIM” but supplies only a short project summary (project name, version, status, purpose and four bullets). It does not include the complete Core v1.0 Project Charter verbatim.

The handoff also condenses the six hardening artifacts and omits their full field-level details, validator triggers, audit payloads, inertness proof obligations and interface requirements. It says “F1–F10” without reproducing the complete F1–F10 taxonomy. Therefore it is not a full standalone handoff, despite being labeled “FULL, COMPLETE”.

The full source transcript and the six extracted hardening artifacts are necessary inputs for any 8b implementation. The abbreviated Charter in the handoff must not be treated as the verbatim Charter.

## 6. Implementation readiness assessment

The design says the remaining work is mechanical implementation, but the contract is not yet complete enough to implement every rule without inventing semantics. Missing or incomplete artifacts include:
- AdvisoryPacket v1.0 JSON Schema and exact versioned field contract;
- RetrievalSet v1.0 JSON Schema and immutable cache content-storage contract;
- AdvisorySection and AdvisoryClaim schemas;
- conflict_notice and FailureRecord schemas;
- determinism-envelope schema and artifact ID generation contract;
- reference-kind registry and cross-subsystem reference validator;
- stop-state severity ordering and packet/local-state aggregation function;
- probe suggestion schema and allow-list;
- confidence/uncertainty scale;
- language/semantic validator contract;
- retrieval source trust/prompt-injection isolation rules;
- advisory memory schema/store and retention contract;
- LoRA dataset approval/provenance/training manifest contract;
- F1–F10 validator implementation and exact audit-code mapping;
- read-only interface guards and authoritative consumer rejection rules;
- A/B inertness harness, CI gates and bit-identical diff report;
- rule-to-schema-to-validator-to-test traceability matrix.

These are not claimed absent from every possible storage location; they are not created or demonstrated in this 8a conversation.

## 7. Tree and implementation state

The final tree discussion in 8a states the 51-directory/328-file tree remains unchanged and explicitly confirms:
- no advisory/ module;
- no AdvisoryPacket schema;
- no RetrievalSet schema;
- no advisory validators;
- no advisory memory store.

That is correct for a design-only chat. No source tree changes were made in 8a.

## 8. Freeze and disposition

The user asked whether the chat could be frozen after receiving the 8b handoff. The assistant declared it frozen and reference-only. The historical freeze is preserved.

The freeze does not prove the design is ambiguity-free or implementation-ready. The defects above must be addressed through the 8b escalation rule: if implementation encounters a design defect, stop and return to 8a for an explicit amendment. Do not silently choose interpretations in 8b.

