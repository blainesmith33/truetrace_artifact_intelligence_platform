## User

1. Formal Evidence Object Schema (Cross-Subsystem Contract)

Right now you conceptually defined “Evidence Objects,” but you haven’t yet frozen:

Field-level schema

Confidence representation

Provenance linking

Hash stability guarantees

Versioning

You should eventually lock something like:

EvidenceObject {
  evidence_id (stable hash)
  type (hash, runtime, fingerprint, stream, structure, perceptual, etc.)
  extractor_version
  source_file_hash
  raw_signal_hash
  parsed_fields
  confidence
  failure_modes
  timestamp
}


Because:

Identity, Quality, Dedupe, Safety, Archive, and Advisory all depend on this contract.

If this is not rigid, determinism will leak.

This is the single most important “spine” of the entire system.

2. Conflict Semantics: What Exactly Is “Conflicting Authoritative Evidence”?

You state:

Conflicting authoritative evidence halts action.

But you should define precisely:

What constitutes a conflict vs. low confidence vs. incomplete evidence?

Is runtime mismatch a conflict or ambiguity?

Is perceptual fingerprint disagreement a conflict or weak signal?

How many independent signals must disagree to trigger “halt”?

This affects:

Identity UNKNOWN vs RESOLVED

Tier-3 duplicate eligibility

PQ monotonicity

Safety halt logic

You’ll want a deterministic rule like:

A conflict exists when two or more Tier-A evidence classes assert mutually exclusive facts with confidence ≥ X.

3. Cut / Edition Ontology Lockdown

You’ve defined “Cut / Edition” as part of identity, but not yet:

How cuts are named canonically

How structural differences are classified

How small deltas (logos, credits, censorship trims) are categorized

Whether “TV cut” vs “Theatrical” vs “Unrated” vs “Extended” is a closed vocabulary or open set

This matters because:

Identity resolution depends on it.

Duplicate Tier-3 depends on it.

Archive naming depends on it.

Filtering & Editing will reference it.

You may eventually want a formal “Cut Descriptor Model”:

Cut = {
  base_release,
  modification_type (extended / censored / restored / alternate edit / director cut),
  delta_runtime,
  delta_segments[],
  authority_level (studio / broadcast / fanedit),
}


Even if you never automate it fully, the ontology should be frozen.

4. Determinism Scope: What Inputs Are Considered “Same State”?

You state determinism as a core principle, but you should define:

Determinism means:

Same:

Files

Extractor versions

Evidence schema

Policies

Thresholds

Advisory cache

→ Must produce identical:

Evidence objects

Identity objects

PQ/EC

Dedupe tiers

Plans

Archive outputs

This implies you’ll eventually need:

Version pinning for extractors

Policy hashes

Threshold versioning

Model hashes (for perceptual fingerprints & advisory layer)

Otherwise, you’ll get “soft drift” across time.

5. Human Review UX Contract (Even if Only Conceptual Now)

Even before building UI, you should lock:

How ambiguity is presented

How conflicts are visualized

How approval is phrased

How audit trails are read

How “UNKNOWN” is navigated

Because your entire philosophy hinges on:

Silence/refusal is preferable to being wrong.

So the system must be comfortable stopping and asking for human judgment without pressure to resolve.

6. One Subtle but Important Boundary: “Identity vs Restoration”

What happens when:

Same cut

Same runtime

Same structure

But one has dirt removal, grain management, AI upscaling, or regrading?

Is that:

Same identity, different quality? (Probably)

Or different edition? (Sometimes studios label them differently)

Or “same identity, different restoration pass”?

You may want an explicit rule:

Restoration and mastering differences never create new identity; they are quality variants unless structural content changes.

Locking this avoids philosophical drift later.

7. When Does the System Stop Forever vs “Stop Until More Evidence Exists”?

You already say:

When unsure, the system must stop.

But stopping can mean:

Permanently undecidable (no amount of local evidence can resolve)

Temporarily undecidable (awaiting manual tagging, user input, better fingerprints)

It may be useful to classify:

HALT: structurally undecidable

PENDING: resolvable with additional evidence

BLOCKED: resolvable only by human declaration

This matters for workflow and mental model.

