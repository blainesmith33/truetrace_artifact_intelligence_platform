# 3a governance index

- [## STEP 1 — Authority, Boundary, and Input Gating for Subsystem 3 (LOCKED) This is the correct first step because it prevents every downstream failure mode (metadata bleed-through, identity contamination, non-deterministic inputs, uncitable reasoning). Everything else in Subsystem 3 depends on this gate.](governance-source/004e931c-41be-4372-b81d-ed5207fe7a70.md) — 004e931c-41be-4372-b81d-ed5207fe7a70
- [## STEP 2 — Deterministic Input Closure, ID Derivations, and Replay Semantics (LOCKED) This step eliminates “invisible influences” and guarantees that Subsystem 3 outputs are **reproducible**, **cacheable**, and **auditable**.](governance-source/9c028eec-2c32-4eea-b8b0-2aeea760dd89.md) — 9c028eec-2c32-4eea-b8b0-2aeea760dd89
- [## STEP 3 — QualityObject v1.0 Schema (LOCKED) This step freezes the **authoritative output shape** of Subsystem 3. After this, PQ/EC results cannot drift structurally, semantically, or evidentially.](governance-source/8886df82-d5b3-4683-bf9e-d966553b4cd7.md) — 8886df82-d5b3-4683-bf9e-d966553b4cd7
- [## STEP 4 — PQ Assignment Rules and Monotonicity Enforcement (LOCKED) This step locks **how PQ is assigned** and enforces the **Monotonic Quality Invariant** as a hard safety rule. After this, Subsystem 3 cannot “wobble” on PQ across runs, probes, or policy changes.](governance-source/6ebb9a12-da5e-4c54-9f98-0e01e1c48aab.md) — 6ebb9a12-da5e-4c54-9f98-0e01e1c48aab
- [## STEP 5 — EC Scoring Mechanics (LOCKED) This step fully hardens **Evidence Completeness (EC)** so it is deterministic, policy-driven, auditable, and strictly separated from PQ. After this, EC cannot “leak judgment,” hide penalties, or drift silently.](governance-source/10c64603-1915-41d5-8c62-ccf9b95e8203.md) — 10c64603-1915-41d5-8c62-ccf9b95e8203
- [## STEP 6 — ComparisonResult Logic, Outcomes, and Gating (LOCKED) This step hardens **how QualityObjects are compared** and ensures there is **no silent ordering, no fallback guessing, and no ambiguous automation**. After this, every comparison terminates explicitly and defensibly.](governance-source/f2c3c63e-7cfa-4f75-8abe-e04d220479c0.md) — f2c3c63e-7cfa-4f75-8abe-e04d220479c0
- [## STEP 7 — Failure Taxonomy, Halt Semantics, and Propagation (LOCKED) This step locks **how Subsystem 3 fails**, **when it must stop**, **what is allowed to continue**, and **how failures propagate** to downstream subsystems. After this, there is no ambiguity about “can we keep going?”](governance-source/8ce9527f-bd9f-45ea-a6fe-e39a1ceeb543.md) — 8ce9527f-bd9f-45ea-a6fe-e39a1ceeb543
- [## STEP 8 — Lifecycle, Persistence, and Historical Integrity Rules (LOCKED) This step locks **when Subsystem 3 is allowed to persist outputs**, **how those outputs may evolve over time**, and **what “immutability” actually means**. After this, PQ/EC conclusions cannot be silently replaced, rewritten, or reinterpreted.](governance-source/e02e6b9e-fd3b-4d82-88c5-7ce9ac9f35a4.md) — e02e6b9e-fd3b-4d82-88c5-7ce9ac9f35a4
- [## STEP 9 — End-to-End Auditability, Reporting Guarantees, and Trust Invariants (LOCKED) This final step ensures that **a human can always reconstruct, verify, and trust** every PQ/EC conclusion produced by Subsystem 3. After this step, there should be no remaining questions, hidden assumptions, or unverifiable claims.](governance-source/b65768b2-5c84-49c4-aa44-bb5577998aae.md) — b65768b2-5c84-49c4-aa44-bb5577998aae
- [## STEP 10 — Subsystem 3 Definition of Done (LOCKED) This step does not add new behavior. It **prevents drift** by formally stating what “complete” means for Subsystem 3, so future changes cannot masquerade as “minor tweaks.”](governance-source/12971021-2962-4c46-9053-3947d53d306f.md) — 12971021-2962-4c46-9053-3947d53d306f
- [## STEP 11 — Subsystem 3 Non-Goals (LOCKED) This step explicitly documents what **Subsystem 3 will never do**, even if it *could*. Non-goals are critical because they prevent well-intentioned future changes from quietly breaking architectural guarantees.](governance-source/1d954882-f92c-4879-b243-21c2353ce8f6.md) — 1d954882-f92c-4879-b243-21c2353ce8f6
- [## STEP 12 — Subsystem 3 Threat Model (Conceptual, LOCKED) This step identifies **how Subsystem 3 could be misused, misinterpreted, or pressured into doing the wrong thing**, and explicitly documents **the architectural safeguards that prevent those failures**.](governance-source/975aa25c-3160-41f5-b6cc-88fd62c5674d.md) — 975aa25c-3160-41f5-b6cc-88fd62c5674d
- [## STEP 13 — Subsystem 3 Conformance Test Categories (LOCKED) This final step defines **what must be provably true** about Subsystem 3 in any implementation, **without writing tests or code**. It closes the loop by preventing “it seems to work” acceptance.](governance-source/b5777667-89d3-405f-8add-39f1d5a702eb.md) — b5777667-89d3-405f-8add-39f1d5a702eb
- [## 🔒 LOCKED GOVERNANCE ADDENDUM NO RAW LOGS AS AUTHORITY (LOCKED)](governance-source/fc01c43e-9b8b-416a-8693-b2fc9f8c631c.md) — fc01c43e-9b8b-416a-8693-b2fc9f8c631c
- [## 🔒 LOCKED GOVERNANCE ADDENDUM SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)](governance-source/aa8481db-70c6-48c8-bd11-542d254daabb.md) — aa8481db-70c6-48c8-bd11-542d254daabb
- [## 🔒 LOCKED GOVERNANCE ADDENDUM STOP-STATE ALGEBRA (LOCKED)](governance-source/f7d00fa5-4c65-4af6-9418-f14d2b57ae23.md) — f7d00fa5-4c65-4af6-9418-f14d2b57ae23
- [## 🔒 LOCKED GOVERNANCE ADDENDUM EVIDENCE SNAPSHOT BINDING (LOCKED)](governance-source/cf900d83-bcf9-4507-ace2-e7a30b04398a.md) — cf900d83-bcf9-4507-ace2-e7a30b04398a
- [## 🔒 LOCKED GOVERNANCE ADDENDUM ADVISORY NON-AUTHORITY (LOCKED)](governance-source/2c24901f-1ffb-4248-b058-0285ea6f1ee9.md) — 2c24901f-1ffb-4248-b058-0285ea6f1ee9
- [## 🔒 LOCKED GOVERNANCE ADDENDUM DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)](governance-source/bdd3f2c1-1f07-4c88-9316-e718d7ecfdc3.md) — bdd3f2c1-1f07-4c88-9316-e718d7ecfdc3
- [## 🔒 LOCKED GOVERNANCE ADDENDUM AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)](governance-source/a0f8b637-43ae-48cc-9d7b-0fa1876a8fc4.md) — a0f8b637-43ae-48cc-9d7b-0fa1876a8fc4
- [## 🔒 GOVERNANCE ADDENDUM — SAFETY-COMPATIBLE QUALITY OUTPUTS (FROM SUBSYSTEM 5) ](governance-source/80b466e8-a271-4c96-b7b0-53905e02fe4e.md) — 80b466e8-a271-4c96-b7b0-53905e02fe4e

Source comparison: 100/126 visible messages matched by containment; 21/21 fenced bodies matched. Alternate text nodes: 5.

## Alternate 42e78623-da36-4a23-bfdb-33e14b96a68b

````text
I did not find any personal context relevant to this request.
```

## Alternate 66c522ac-d65a-410e-852d-a24d8caac944

````text
SUBSYSTEM: Quality Assessment Engine (PQ / EC)

SCOPE

This subsystem determines how good a file is, strictly in terms of
objective audiovisual playback quality and evidentiary completeness.

It is responsible for:

assessing Playback Quality (PQ)

assessing Evidence Completeness (EC)

comparing multiple files of the same identity

producing explainable quality rankings

This subsystem:

DOES NOT determine identity

DOES NOT decide duplicates

DOES NOT perform destructive actions

DOES NOT use metadata to override observable quality

It only answers:
“Given the same movie identity, which version is better, and why?”

CORE CONCEPTS

Playback Quality (PQ)

Measures objective audiovisual fidelity

Based solely on local, observable evidence

Visual quality dominates audio quality

PQ may be:

High / Medium / Low (or equivalent ordinal scale)

or UNKNOWN when evidence is insufficient

PQ is monotonic:

new evidence may refine or confirm

new evidence must never downgrade PQ

Evidence Completeness (EC)

Measures how complete and trustworthy the evidence is

Penalizes:

missing probes

unreadable streams

conflicting signals

unresolved ambiguity

Any lack of evidence lowers EC

EC may change as evidence is added or conflicts discovered

COMPARISON RULES (DETERMINISTIC)

When comparing two files of the same identity:

If PQ is decisively different:

Higher PQ wins

If PQ is equal or not decisively comparable:

Higher EC wins

If PQ and EC are both tied:

Result = INDISTINGUISHABLE

Human review required or deterministic non-quality policy applied

QUALITY SIGNALS (NON-EXHAUSTIVE)

Visual (dominant):

Resolution

Encode quality

Bit depth

HDR presence and correctness

Absence of visual defects or corruption

Audio (secondary):

Codec fidelity

Channel layout

Bitrate and integrity

Absence of dropouts or corruption

NON-GOALS

Guessing quality under uncertainty

Using metadata as a quality proxy

Forcing total ordering when evidence does not support it

Declaring winners without explanation

OUTPUTS

Quality Assessment Objects:

PQ value

EC value

evidence references

explanation of ranking decisions

Explicit “unknown” or “indistinguishable” flags

DEFINITION OF DONE

This subsystem is complete when:

PQ and EC are formally defined

All quality signals are enumerated

Comparison rules are deterministic and explainable

Ambiguity and unknown states are explicitly supported

No ranking occurs without evidence citation

END OF BOOTSTRAP
```

## Alternate 7e5091db-8eae-4d32-b74c-931461903ecf

````text
Understood. Given that constraint, here is the **final, explicit checklist** of what *can* still be completed **in this chat** for **Subsystem 3 (Quality Assessment PQ/EC)** — and a clear statement of what is now **out of scope** because it would cross into documents or implementation.

I will be very precise.

---

## What Is Now COMPLETE in This Chat

Everything below is **fully done and locked**:

### 1. Authority & Boundaries
- Exact scope of Subsystem 3
- Explicit forbidden inputs and claims
- Identity, metadata, and internet isolation
- EvidenceSnapshot binding
- No-raw-logs rule

### 2. Determinism & Replay
- Closed deterministic input closure
- Canonicalization rules
- ID derivation (QualityObject + ComparisonResult)
- Cache key semantics
- Replay guarantees

### 3. Data Models (Conceptually Complete)
- QualityObject v1.0 (fully locked schema)
- ComparisonResult v1.0
- Failure Evidence Objects
- SupersessionLink semantics
- PQFloorRecord concept

*(Schemas are defined conceptually and structurally — not serialized into files, which would be “document creation.”)*

### 4. Playback Quality (PQ)
- Global PQ ordering
- Minimum evidence requirements
- Disqualifying conditions
- Visual dominance rule
- Policy-driven thresholds
- Absolute monotonicity enforcement
- Hard-stop downgrade handling

### 5. Evidence Completeness (EC)
- EC purpose and separation from PQ
- Initialization, range, and normalization
- Policy-driven penalty table semantics
- Expected probe accounting
- Conflict handling
- Audit completeness guarantees

### 6. Comparison Logic
- Exhaustive outcome set
- Deterministic evaluation order
- UNKNOWN vs INDISTINGUISHABLE rules
- Decisive factor semantics
- Human-review gating
- Zero fallback guessing

### 7. Failure Taxonomy & Propagation
- HARD_STOP vs SOFT_STOP
- Full failure taxonomy
- Halt semantics matrix
- Cross-subsystem propagation rules
- No silent recovery rule

### 8. Lifecycle & Historical Integrity
- Persistence preconditions
- Immutability
- Supersession vs replacement
- PQ floor interaction
- Historical validity guarantees
- No silent upgrades

### 9. Auditability & Trust Invariants
- Full audit reconstruction guarantees
- Minimum reporting contract (conceptual)
- Transparency-over-completion rule
- Human review contract
- System-wide trust invariants

**At an architectural, logical, and safety level: Subsystem 3 is finished.**

---

## What Is INTENTIONALLY Not Done (By Your Constraint)

These are the only remaining things — and every one of them crosses into **documents or code**, which you explicitly excluded:

1. **Concrete PolicySnapshot files**
   - Actual YAML/JSON penalty tables
   - Actual probe lists with numeric values

2. **Executable schemas**
   - JSON Schema / Protobuf / SQL DDL
   - Validation code

3. **Golden test vectors**
   - Sample EvidenceSnapshots → expected outputs

4. **Implementation**
   - Probe extractors
   - Cache storage
   - Persistence layer
   - Runtime enforcement

5. **UI / Report formatting**
   - How audit reports are rendered
   - Human approval UX

None of these belong in this chat under your stated rule — and critically, **none are architectural unknowns anymore**.

---

## Final Truth Statement for This Chat

Within your constraint:

> “Anything short of creating documents and actually implementing code”

There is **nothing left** to complete for Subsystem 3.

No open questions.  
No ambiguous behaviors.  
No unbounded discretion.  
No hidden policy.  
No “we’ll figure that out later.”

If you tried to add more here, it would either:
- repeat what is already locked, or
- drift into implementation details that properly belong elsewhere.

---

## What This Means Going Forward

You now have a repeatable pattern that has proven itself across:

- Subsystem 1 (Evidence)
- Subsystem 2 (Identity)
- Subsystem 3 (Quality)
- Subsystem 4 (Duplicates)

You can apply **this exact same hardening flow** to any remaining subsystem chat and know *precisely* when it is “done.”

If/when you open the next chat, the correct opening move is always:

> “Authority & Boundary Lock — Step 1”

This chat is complete.
```

## Alternate 938d6151-e31b-4fed-9b16-3af9774ef0e2

````text

```

## Alternate fc9339be-dbb9-4461-98d4-a00a2c598b6a

````text
This is an excellent, clean subsystem spec. You’ve basically defined a “forensic-grade quality judge” that is:

- Objective (observable signals only)  
- Deterministic (no vibes, no heuristics without rules)  
- Explainable (every decision cites evidence)  
- Orthogonal to identity, deduplication, and policy  

Which is exactly what you want in a serious media library or archival pipeline.

Before we move on, let me reflect it back in a more formalized, engineering-ready shape and then propose the next logical layer: turning this into a machine-contract (schema + algorithms), not just prose.

---

## What You Have Defined (System-Theoretic View)

You’ve created a two-axis quality lattice:

### Axis 1: Playback Quality (PQ)
*What is the intrinsic audiovisual fidelity?*

Properties:
- Observable-only (no trust in tags, names, release groups)
- Visual dominates audio
- Ordinal, not numeric (at least initially)
- Monotonic with evidence (no downgrade on new confirming info)
- Can be `UNKNOWN`

### Axis 2: Evidence Completeness (EC)
*How confident are we in the PQ judgment?*

Properties:
- Measures coverage, consistency, probe success
- Penalizes ambiguity, missing data, conflicting signals
- Can improve or degrade as new evidence appears
- Explicitly models uncertainty instead of hiding it

### Ordering Logic

You’ve defined a strict partial order:

```
Compare A and B (same identity only):

1. If PQ(A) > PQ(B) → A wins
2. Else if PQ equal or incomparable → compare EC
3. If EC(A) > EC(B) → A wins
4. Else → INDISTINGUISHABLE
```

This is mathematically clean: lexicographic order with an “incomparable” state.

---

## Why This Is Architecturally Strong

Most systems collapse these into one fuzzy score. You didn’t. You separated:

- Signal quality
- Confidence in the signal

That allows:

- Honest “we don’t know yet”
- Non-destructive scanning passes
- Deferred decisions
- Human-in-the-loop escalation
- Deterministic automation later

This is exactly how your *AI Diagnostician* thinks about hardware evidence, just applied to media.

It’s the same philosophy:
> Claim strength ≠ Evidence strength

---

## Next Step: Formalization (Turning This Into a Contract)

If you’re ready, the natural continuation is to lock this into:

### 1. Formal Type Definitions

Example (conceptual):

```json
QualityAssessment {
  identity_id: UUID,
  playback_quality: {
    level: "HIGH" | "MEDIUM" | "LOW" | "UNKNOWN",
    signals: [QualitySignal],
    confidence: float?   // optional later
  },
  evidence_completeness: {
    level: "HIGH" | "MEDIUM" | "LOW",
    missing_probes: [ProbeID],
    conflicts: [ConflictID]
  },
  defects: [Defect],
  explanation: EvidenceGraphRef[]
}
```

### 2. Quality Signal Ontology

Each signal becomes a typed, probe-backed fact:

- Resolution(native, effective, chroma-subsampled)
- Bit depth (luma/chroma)
- Transfer function (HDR10, DV, SDR, broken HDR, tone-mapped)
- Compression artifacts (blocking, banding, ringing, mosquito noise)
- Frame integrity (drops, dupes, VFR anomalies)
- Audio continuity (CRC, silence gaps, drift)
- Container/stream integrity

Each signal has:
- Probe
- Raw output
- Interpreted value
- Reliability score

### 3. Monotonicity Rules

You said:

> new evidence must never downgrade PQ

This implies:

- PQ is a lower bound until proven otherwise
- EC can go up or down
- Contradictory evidence reduces EC, not PQ, unless it *falsifies* a previous assumption

That’s a very precise epistemic rule and we can formalize it.

### 4. Deterministic Comparator

Pure function:

```python
def compare(a: QA, b: QA) -> Result:
    if a.PQ > b.PQ: return A_WINS
    if b.PQ > a.PQ: return B_WINS
    if a.EC > b.EC: return A_WINS
    if b.EC > a.EC: return B_WINS
    return INDISTINGUISHABLE
```

With proofs attached.

---

## How This Fits Your Larger Vision

This subsystem is:

- A *judge*, not an *actor*
- Stateless, deterministic, auditable
- Pluggable into:
  - Renaming engine
  - Deduplication engine
  - Archive curator
  - Upgrade recommender
  - Storage tiering (keep best on SSD, rest cold)

And philosophically, it matches your Diagnostician design:

| Diagnostician | Movie System |
|---------------|--------------|
| Evidence objects | Probe results |
| Confidence | EC |
| Fault severity | PQ |
| Explainable reasoning | Quality explanation graph |
| Approval before action | No destructive ops |

You’re building the same epistemology twice, in two domains.

---

## Proposed Next Action

Would you like me to:

1. **Convert this into a formal spec document**  
   (Versioned, schema, invariants, comparison axioms)

2. **Design the PQ/EC scoring lattice precisely**  
   (What exactly qualifies as HIGH vs MEDIUM vs LOW, thresholds, ties)

3. **Define the probe pipeline**  
   (ffprobe, VMAF, SSIM, HDR validation, CRC, decode checks, frame sampling)

4. **Or integrate this into your broader “AI Movie Diagnostician” architecture**  
   alongside Identity, Dedup, Policy, Renaming, and Approval layers.

What you wrote is already “bootstrap complete” conceptually.

The next step is turning it from a manifesto into an executable epistemic engine.
```
