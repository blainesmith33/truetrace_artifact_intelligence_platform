## Assistant

Proceeding. I will now drill down and lock down Subsystem 2 until I can truthfully state the stopping sentence you requested.

Below are the remaining hardening blocks for **Subsystem 2: Identity Resolution & Cut Logic**, written as **copy/paste “LOCKED SPEC”** sections. I am making safe, conservative defaults where your text left degrees of freedom, explicitly to prevent drift.

---

# 🔒 SUBSYSTEM 2 — LOCKED GOVERNANCE ADDENDUM (v1.0)

### Binding Rule (LOCKED)
Any persisted conclusion or action-affecting artifact produced by or relying on Subsystem 2 MUST bind to an immutable `evidence_snapshot_id` (and `policy_snapshot_id`) and MUST NOT cite raw logs or transient extractor output as authority.

Minimum binding in IdentityObject:
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `supporting_evidence_ids[]` (or authoritative reference to the snapshot contents)

### Compatibility Rule (LOCKED)
Subsystem 2 MUST enforce schema compatibility as follows:
- Strict required fields: missing required fields ⇒ hard fail
- Tolerant unknown fields: unknown optional fields ⇒ ignore (no semantic interpretation)
- Unsupported schema versions ⇒ hard fail (no best-effort parsing)

---

# 🔒 1) LOCAL EVIDENCE TAXONOMY FOR IDENTITY RESOLUTION (LOCKED)

## 1.1 Allowed Evidence Inputs (LOCKED)
Subsystem 2 MAY consume only:
- EvidenceObjects v1.0 (Tier A, Tier B)
- PolicySnapshot v1.0
- EvidenceSnapshot record (`evidence_snapshot_id`)
- Optional AdvisoryPackets (non-authoritative)
- Non-authoritative claimed identity observation (filename/folder parse)

Subsystem 2 SHALL NOT:
- probe files directly
- access raw streams
- consult online sources directly
- treat metadata tags as authoritative evidence

## 1.2 Identity-Relevant Claim Types (LOCKED)
Each claim type below is categorized by:
- authority tier allowed
- role in identity resolution: **DISCRIMINATOR** or **CORROBORATOR**
- typical failure handling

### Tier A Claim Types (Authoritative)
**A1. `runtime_ms`**  
- Role: DISCRIMINATOR  
- Notes: must include method + uncertainty; tolerance comes from PolicySnapshot  
- Failure: missing ⇒ UNKNOWN_PENDING; conflict ⇒ CONFLICT

**A2. `frame_count`**  
- Role: DISCRIMINATOR  
- Notes: if unavailable for VFR, may be missing; never guess  
- Failure: missing ⇒ UNKNOWN_PENDING; conflict ⇒ CONFLICT

**A3. `video_stream_hash_bitstream`**  
- Role: DISCRIMINATOR  
- Notes: canonical elementary bitstream hash; stable across remux  
- Failure: missing ⇒ UNKNOWN_PENDING; conflict across files ⇒ indicates not same encode/cut

**A4. `audio_stream_hash_bitstream`**  
- Role: DISCRIMINATOR (secondary)  
- Notes: supports distinguishing different masters; not alone sufficient to define identity  
- Failure: missing ⇒ UNKNOWN_PENDING

**A5. `chapter_structure_signature`**  
- Role: DISCRIMINATOR (strong when present)  
- Notes: chapter counts/timestamps as structural signals  
- Failure: absent chapters is not a failure; record as explicit “not present”

**A6. `scene_change_signature` (deterministic only)**  
- Role: DISCRIMINATOR  
- Notes: must be computed deterministically; platform variance must be declared  
- Failure: missing ⇒ UNKNOWN_PENDING; conflict ⇒ CONFLICT

**A7. `container_track_layout`**  
- Role: CORROBORATOR  
- Notes: track count/order can vary by mux; never decisive alone  
- Failure: never causes CONFLICT by itself; only lowers confidence if inconsistent

### Tier B Claim Types (Derived/Heuristic)
**B1. `perceptual_video_fingerprint`**  
- Role: CORROBORATOR (may become discriminator only under policy allowance)  
- Notes: never resolves conflicts; never overrides Tier A  
- Failure: missing ⇒ no penalty unless policy requires; disagreement ⇒ reduces confidence / increases ambiguity

**B2. `perceptual_audio_fingerprint`**  
- Role: CORROBORATOR  
- Notes: same constraints as B1

## 1.3 Minimum Evidence Requirements by Outcome (LOCKED)

### To emit `RESOLVED`
Subsystem 2 MUST have, at minimum:
- `runtime_ms` (Tier A) AND
- at least one strong structural discriminator: (`scene_change_signature` OR `chapter_structure_signature` OR `frame_count`) AND
- no authoritative conflicts (per global conflict algebra)

Additionally:
- Title/Year/Cut may be sourced from local memory or human declaration, but **structural/cut classification must not contradict Tier A evidence**.

### To emit `UNKNOWN_PENDING`
- One or more required Tier A discrimin

