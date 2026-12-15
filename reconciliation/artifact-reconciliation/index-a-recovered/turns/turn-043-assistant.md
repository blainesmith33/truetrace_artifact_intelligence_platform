## Assistant

Understood. You just pasted your **Subsystem 2 working notes**, and you are asking (within the boundaries of **Identity Resolution & Cut Logic**) whether I have questions or suggestions before we begin locking it down in the same “forensic, no-drift” way.

Yes — I have **specific questions and upgrades** that will materially improve cleanliness, determinism, and safety. Then I will propose the exact “LOCKED” sections you should add to Subsystem 2 to close all remaining gaps.

I will stay strictly inside Subsystem 2 boundaries: identity, cut logic, ambiguity/conflict, and mislabel logic (descriptive).

---

## Questions we must lock for Subsystem 2 before formalizing the taxonomy

### 1) What is the authoritative input set Subsystem 2 is allowed to use?
You have the right intent (“local evidence dominates; online advisory can’t override”), but Subsystem 2 needs an explicit rule:

- Subsystem 2 can only consume:
  - EvidenceObjects (Tier A/B) + PolicySnapshot
  - optional AdvisoryPackets (non-authoritative)
  - claimed identity from filename/folder (non-authoritative *observation*)

We must explicitly forbid direct file access, direct probing, or “peeking at metadata” outside EvidenceObjects. Otherwise the boundary leaks.

**Lock:** Subsystem 2 is a pure function over EvidenceObjects + PolicySnapshot + (optional) AdvisoryPackets.

---

### 2) What is your canonical internal representation of identity candidates?
You wrote “categorical externally, numerical internally.” Good idea, but it needs a strict definition.

You need a formal internal “IdentityCandidate” structure that includes:

- `title_normalized` (string)
- `year` (int or unknown)
- `cut_descriptor_id`
- `candidate_id` (hash)
- `supporting_evidence_ids[]`

This prevents downstream drift like “title matching” being implemented 3 different ways later.

---

### 3) How does Subsystem 2 obtain Title/Year at all from *local evidence*?
This is the biggest subtlety: local evidence (runtime, structure, hashes) usually cannot directly yield a human title/year unless you have:

- prior local database mappings (your own catalog memory), OR
- embedded tags inside file (but you said metadata is non-authoritative), OR
- online lookup (advisory only), OR
- manual human input.

So Subsystem 2 must explicitly support identity resolution modes:

- **Mode 1: Library-known mapping** (local index from prior approvals; still “local” because it is your system’s own recorded decision artifacts)
- **Mode 2: Advisory-assisted hypothesis** (RAG suggests title/year but cannot decide)
- **Mode 3: Human declaration** (BLOCKED_HUMAN path)

If you don’t lock this, Subsystem 2 will implicitly become dependent on metadata or online searches.

**Recommendation:** formally define “Local Identity Memory” as a local artifact store of past identity resolutions, treated as *derived local inference* (still below direct evidence).

---

### 4) What exactly is “Local Evidence Taxonomy for Identity Resolution”?
We should freeze the taxonomy into **claim types** and **evidence classes**, aligned with EvidenceObject fields:

**Tier A identity-relevant claims:**
- runtime_ms (with method)
- frame_count
- stream hashes (bitstream)
- chapter structure
- scene change signature (if deterministic)
- container structure (track count, ordering)

**Tier B identity-relevant claims:**
- perceptual fingerprints

But we must also assign **roles** to each claim:
- discriminator (strong)
- corroborator (weak)
- advisory-only (non-binding)

This gives determinism to weighting and confidence.

---

### 5) How are “Formal Cut Differentiation Rules” defined mechanically?
We must lock:
- what constitutes a “structural difference”
- what tolerance bands exist (runtime ms, frame count)
- how to classify tiny deltas (studio logos, censor bleeps, credit scroll)
- whether “same cut” requires segment-level matching vs just runtime+fingerprints

**Important safety rule inside Subsystem 2:**  
When cut status is uncertain, identity must remain UNKNOWN (not “assume theatrical”).

---

### 6) Mislabel detection must have an explicit “claimed identity parsing” spec
Right now mislabel is conceptually defined, but you need:
- filename/folder parser rules (deterministic)
- normalization rules (case folding, punctuation, year parsing)
- explicit output: “claimed identity” object
- explicit rule: claimed identity is never authoritative

Otherwise two machines parse filenames differently and you get drift.

---

## Suggestions to make Subsystem 2 cleaner and more “AI Diagnostician hardened”

### A) Add a formal “Identity Resolution State Machine”
Subsystem 2 should not just output RESOLVED/UNKNOWN; it should record:

- which evidence requirements were satisfied
- which were missing
- which hypotheses were generated
- why each hypothesis was rejected

This is your “forensic narrative,” but still structured.

---

### B) Replace “Formal evidence weighting math” with a policy-driven scoring rubric
You mentioned “formal evidence weighting math (still internal).” Good — but do not hardcode it.

Make it:
- policy-driven
- categorical externally, numeric internally
- deterministic tie-handling

Example structure (internal):
- each claim type provides a score contribution if present and consistent
- conflicts immediately trigger CONFLICT state (Step 2 rules)
- missing required claims trigger UNKNOWN_PENDING

This keeps the spec implementable without inventing.

---

### C) Define a strict rule for advisory usage inside Subsystem 2
Advisory can:
- propose candidate title/year/cuts
- list known cuts for a title

Advisory can NEVER:
- raise RESOLVED confidence above threshold by itself
- break ties between two locally consistent hypotheses
- override missing local evidence requirements

This needs to be explicit.

---

## What I recommend adding to Subsystem 2 now (copy/paste)

Below is a **LOCKED ADDENDUM** that will close the gaps before we drill down into the taxonomy and cut rules.

### 🔒 Subsystem 2 — LOCKED ADDENDUM: Inputs, Candidate Model, and Advisory Boundaries (v1.0)

- **Pure-function boundary:**  
  Subsystem 2 SHALL operate only on EvidenceObjects v1.0 + PolicySnapshot v1.0, plus optional AdvisoryPackets (non-authoritative) and non-authoritative claimed identity observations (filename/folder). Subsystem 2 SHALL NOT probe files directly, access raw media, or consult online sources directly.

- **IdentityCandidate model (internal, deterministic):**  
  Identity hypotheses SHALL be represented internally as canonical IdentityCandidates:  
  `{title_normalized, release_year_or_unknown, cut_descriptor_id_or_unknown, supporting_evidence_ids[]}`.  
  IdentityCandidates MUST be content-addressed by hash and MUST be reproducible given identical inputs.

- **Title/Year acquisition constraints:**  
  Title and release year are not assumed to be derivable from local evidence alone. Subsystem 2 SHALL support:  
  (a) local prior-decision memory (derived local inference),  
  (b) advisory-assisted hypothesis generation (non-binding), and  
  (c) explicit human declaration (BLOCKED_HUMAN) when evidence cannot decide.  
  In all cases, local evidence remains the deciding constraint; advisory cannot force resolution.

- **Advisory usage rule:**  
  AdvisoryPackets may propose candidate identities/cuts, but Subsystem 2 MUST NOT:  
  - treat advisory claims as authoritative,  
  - raise resolution to RESOLVED solely on advisory input, or  
  - break ties between locally consistent hypotheses.

- **Claimed identity parsing (non-authoritative):**  
  Filename/folder “claimed identity” SHALL be parsed deterministically into `{title_guess, year_guess, cut_guess}` and stored only as an observation used for mislabel comparison. It MUST NEVER be used as evidence for resolution.

---

## Next step inside Subsystem 2 (what we do now)

Now that we’ve identified the true gaps, the next internal step is to **lock the four items you listed**, but in a hardened form:

1) **Define the Local Evidence Taxonomy for Identity Resolution**  
2) **Formal Cut Differentiation Rules**  
3) **Mislabel Detection Logic**  
4) **Internal evidence weighting rubric** (policy-driven)

If you want to continue immediately, say:

**“Proceed with 1: Local Evidence Taxonomy for Identity Resolution.”**

And I will draft the taxonomy as a locked table of:
- claim_type
- tier
- discriminator/corroborator role
- minimum required set for RESOLVED
- failure/unknown handling

I will not widen scope beyond Subsystem 2.

