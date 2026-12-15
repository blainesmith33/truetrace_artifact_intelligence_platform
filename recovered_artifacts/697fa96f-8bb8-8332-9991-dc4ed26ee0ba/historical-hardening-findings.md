## Original message 38600f83-3c45-4773-84cc-51df7ebdce5e

### naming.py — hardening notes (no file changes yet)

What’s solid / deterministic already:
- **Deterministic render**: fixed-order forbidden char scan, no set/dict iteration, no randomness.
- **OptionalBlock semantics**: only suppresses when *all* errors are `MISSING_FIELD` (good; doesn’t hide invalid values).
- **Sanitization**: collapses whitespace, strips trailing `.`, blocks `.` / `..` / empty.

Hardening deltas I’m flagging (we’ll decide after we see how callers use this):
1) **Return type mismatch in practice**: `render_name()` returns a `RenderFailure` *instance* (exception object) rather than raising. That’s OK if the rest of the subsystem treats failures as returned objects, but we need to confirm `build.py` handles it consistently (no accidental `except RenderFailure` on a returned value).
2) **Codec type-check ordering**: in `FieldRef.render()`, codec mapping happens **before** ensuring `value` is a `str`. If a non-str slips through for codec fields, the error becomes `"unmapped_codec"` instead of “invalid type”. Might be fine, but it’s a correctness detail worth tightening if `build.py` isn’t already strict.
3) **Field-level validation is absent here** (year range, runtime positivity, etc.). That’s fine *if* `build.py` enforces it before calling renderer; we’ll verify there.

No replacements yet; we need to see how templates/profiles and build pipeline consume this.

## Next file to paste
`src/aletheia_forensis/archive/naming_templates.py`

---

## Original message e43966a1-da24-41cc-bbde-c5b5829057aa

### naming_templates.py — hardening notes (still no file changes yet)

What’s already excellent:
- **Pure structure**: templates define only AST shape; renderer semantics live in `naming.py` (clean separation).
- **Deterministic registries**: static dict literals, no dynamic generation.
- **Optionality is explicit**: cut and evidence blocks are isolated, so missing evidence doesn’t block identity.

Hardening deltas I’m flagging (these become actionable once we see how `build.py` selects profiles/templates and handles KeyError):
1) **KeyError surface**: `get_template/get_profile` raise `KeyError`. That’s fine, but we need to ensure `build.py` converts this into a *schema-valid* unresolved/error path (not a crash) if profile/template IDs are user-configurable.
2) **Profile “must not produce empty output” is a docstring-only rule**: enforcement belongs either in `build.py` or in a small invariant check inside this module. We’ll verify if it’s enforced downstream.
3) **Field completeness**: templates reference fields like `RESOLUTION_WIDTH/HEIGHT`, codecs, channels. We need to ensure `build.py` only uses evidence-bearing profiles when those fields are actually present/authoritative (or accepts the OptionalBlock blanking behavior intentionally). We’ll confirm.

No replacements yet.

## Next file to paste
`src/aletheia_forensis/archive/build.py`

---

## Original message efcb13c7-3c56-4fd3-a635-358b8d913cc4

### build.py — drill-down hardening findings (actionable, likely file changes later)

This file is the **first place** we can see concrete hardening gaps against your locked global governance. I’m not issuing replacements yet because we still need to confirm what the schema objects (`ArchiveEntry`, `UnresolvedItemEntry`) require/validate.

#### 1) Determinism risk: iteration order is currently input-order dependent
`resolved_items` and `unresolved_items` are `Iterable[Dict[str, Any]]`. Right now you append entries in whatever order the caller provides.

That is a classic determinism leak: if upstream produces the same *set* of items in different order (or uses dict iteration), your output tuples (and any derived IDs downstream) can differ.

**Hardening expectation:** builder should deterministically sort before emitting tuples, using a stable key (e.g. `identity_object_id`, `quality_object_id`, `source_path`, and for unresolved: `stop_state`, `reason_codes`, `related_object_ids`).  
Whether this already happens upstream is irrelevant—7a should harden locally.

#### 2) Toolchain manifest binding is missing for NamingProposal (likely governance violation if persisted)
Your global governance requires **all persisted artifacts** to reference `toolchain_manifest_id`. `NamingProposal` currently has:

- `evidence_snapshot_id`
- `policy_snapshot_id`
- but **no `toolchain_manifest_id`**

If `NamingProposal` is ever persisted or included inside a persisted `CatalogOutput`, this is a hard fail under governance.

We need to confirm in `object.py` / `output.py` whether naming proposals are persisted, and if so, we’ll harden by adding `toolchain_manifest_id` plumbing here.

#### 3) Schema/version enforcement for NamingProposal is currently “string-only”
`NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"` exists, but:
- there is no corresponding JSON schema shown in your `archive/schemas/` list
- there is no validator invoked here

This is fine **only if NamingProposal is explicitly ephemeral/non-persisted**. If it’s part of persisted output, we’ll need either:
- a schema + strict validation, or
- remove it from persisted artifacts and treat it as runtime-only.

We’ll confirm where it flows when we see `output.py` + schemas.

#### 4) Renderer failure handling is silent
If `render_name()` returns a failure, you just don’t set `rendered_name` and proceed.

That might be acceptable (naming is descriptive), but from a hardening standpoint:
- you may want to preserve **why** naming failed (missing fields vs invalid codec vs length) in a diagnostic field so presentation can explain “why name missing”.
- whether the schemas support that depends on `ArchiveEntry.metadata` and/or `CatalogOutput`.

We’ll confirm in `object.py` and `output.py`.

#### 5) Field key typing mismatch risk (depends on upstream)
`render_name()` expects `Dict[FieldEnum, object]`, but you pass `fields = item.get("fields", {})` which (very likely) contains **string keys** from earlier serialization.

That causes systematic “missing field” failures without being obvious. Hardening options include:
- normalize string keys to `FieldEnum` before render, hard-failing unknown keys, or
- accept both and map best-effort.

Which is acceptable depends on what the rest of the archive subsystem claims about strictness—again: `object.py` / schema will tell us.

---

## Next file to paste
`src/aletheia_forensis/archive/object.py`

---

## Original message e88785bb-9f81-4e64-af10-4ea39328b7fc

### object.py — drill-down hardening findings (this *does* surface concrete issues)

This file is close, but there are **two governance-level hardening gaps** and **one determinism trap** that we should fix once we confirm how output objects persist these.

#### 1) Toolchain manifest binding is missing (likely hard fail for persisted artifacts)
Per your locked governance:

> “Toolchain Manifest is mandatory for any run producing persisted artifacts…  
> All persisted artifacts must reference toolchain_manifest_id. Missing manifest => HARD FAIL.”

`ArchiveEntry` and `UnresolvedItemEntry` currently include:
- `schema_version`
- `evidence_snapshot_id`
- `policy_snapshot_id`

…but **no `toolchain_manifest_id`**.

Given these are clearly persisted-ish artifacts (they have schemas and stable IDs), this is almost certainly a violation unless archive outputs are explicitly “non-persisted runtime only” (unlikely since you have `ArchiveEntrySchema_1.json` etc).

So we should expect a required hardening change:
- add `toolchain_manifest_id: str` to both dataclasses
- include it in `to_dict()`
- include it in the ID payload
- update schemas + tests accordingly

We’ll verify the schema JSON files and `output.py` to ensure consistency.

#### 2) Stop-state algebra is not enforced here (only schema tag is enforced)
Your docstring says “Stop-state algebra enforced via schema validation,” but **this class currently does not enforce it**, and nothing in this file validates the `stop_state` is one of:

`RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL`

If schema validation truly happens elsewhere, that might be okay, but for hardening:
- either `UnresolvedItemEntry.__post_init__` must enforce the allowed set (strong)
- or we must confirm `naming_schemas.py` validates it before objects are constructed (possible, but build.py constructs objects directly, so object-level enforcement is safer and deterministic).

Given your broader repo pattern (Subsystem 6 termination hardens invariants locally), object-level validation is consistent.

#### 3) Determinism trap: `metadata` dict is part of ID payload
`ArchiveEntry.__post_init__` computes `archive_entry_id` over `self.to_dict(include_id=False)`, which includes:

```py
"metadata": self.metadata
```

Even if canonical JSON is used downstream, **metadata can be non-deterministic** if:
- it contains dicts with unstable key order (canonicalization may fix that),
- or contains types that serialize inconsistently,
- or includes runtime-only data (timestamps, etc.)

Right now `build.py` passes `metadata={}` so it’s harmless, but the moment anyone uses metadata, it can silently change IDs and break reproducibility.

Hardening options:
- enforce `metadata` must be JSON-serializable primitives only and canonicalizable; OR
- exclude `metadata` from ID payload (treat it as descriptive, not identity-bearing); OR
- require metadata to be a canonical JSON string blob instead of arbitrary dict.

Which is correct depends on intended semantics, but the safest governance-aligned choice is:
- **IDs should be derived only from deterministic envelope-bound fields.**
Metadata is usually descriptive → it should not affect IDs.

We’ll confirm expected behavior once we see:
- `ids.py` (to confirm canonicalization rules)
- the JSON schemas (do they treat metadata as part of the schema? likely yes)
- and `output.py` (does it persist metadata?)

---

## Next file to paste
`src/aletheia_forensis/archive/ids.py`

---

## Original message 9744acb2-353d-4ff9-be0e-f7b5a87516de

### ids.py — drill-down hardening findings

This is clean and deterministic.

What it guarantees:
- **Canonical JSON bytes** + **blake3** → stable content-addressed IDs.
- No hidden salt, no environment dependence.

Hardening note (ties back to object.py):
- Because IDs depend on the entire payload, **any descriptive field included in `to_dict(include_id=False)` becomes identity-bearing**.
- So the earlier `metadata` concern is real: canonicalization makes ordering stable, but it does **not** protect you from “metadata drift changes IDs.”

So the “what belongs in ID payload” question is now a concrete hardening target:
- keep IDs tied to envelope-bound fields only.

We’ll settle that once we see how the output artifacts are persisted/validated (schemas + output containers).

## Next file to paste
`src/aletheia_forensis/archive/output.py`

---

## Original message 13a881d7-50f2-455f-abff-45deb69a3f90

### output.py — drill-down hardening findings (this confirms real fixes are needed)

This file makes two things **unambiguous**:

1) **Archive artifacts ARE persisted outputs**
2) Several **locked governance requirements are currently violated**

I’ll be precise and non-speculative.

---

## Confirmed facts from `output.py`

### A) `CatalogOutput` is explicitly the persisted artifact
> “Final output artifact of Subsystem 7 — Naming & Archive.  
> This is the ONLY object that downstream systems should consume.”

Therefore:
- `ArchiveEntry`
- `UnresolvedItemEntry`
- `ArchiveList`
- `UnresolvedList`
- `CatalogOutput`

are all part of a **persisted artifact graph**.

This removes all ambiguity from earlier questions.

---

## Hard violations now confirmed

### 1) ❌ Toolchain manifest binding is missing everywhere in Subsystem 7 outputs

Per **GLOBAL GOVERNANCE (LOCKED)**:

> Toolchain Manifest is mandatory for any run producing persisted artifacts  
> All persisted artifacts must reference `toolchain_manifest_id`  
> Missing manifest ⇒ HARD FAIL

None of the following include `toolchain_manifest_id`:
- `ArchiveEntry`
- `UnresolvedItemEntry`
- `ArchiveList`
- `UnresolvedList`
- `CatalogOutput`
- `NamingProposal` (also persisted indirectly if included in output)

This is **not optional** and **not stylistic**.  
Subsystem 7 is currently **non-compliant** with global governance.

This will require:
- field additions
- constructor changes
- ID payload changes
- schema updates
- test updates

We are now officially in “code will be changed” territory.

---

### 2) ❌ Determinism violation: unordered inputs → ordered outputs not enforced here

`ArchiveList.rows` and `UnresolvedList.rows` are assumed deterministic, but:
- `build_catalog()` does not sort
- `presentation.py` must enforce ordering

We have not yet verified that `presentation.py` **always** sorts and that no caller bypasses it.

We must inspect that file before touching anything.

---

### 3) ❌ Metadata is identity-bearing without governance justification

Both:
- `ArchiveEntry.metadata`
- `CatalogOutput.metadata`

are included in persisted outputs.

But:
- `ArchiveEntry.metadata` **affects ID generation**
- `CatalogOutput.metadata` is ungoverned and unconstrained

This violates:
> “Descriptive data must not influence decisions or identity”

IDs must not depend on mutable/descriptive metadata.

This must be hardened.

---

### 4) ❌ Schema enforcement is incomplete at object boundaries

You rely on “validation handled elsewhere”, but:
- Objects are constructed directly in `build.py`
- No schema validation is invoked before persistence
- Some invariants (stop-state legality, toolchain binding) are not enforced anywhere

Given how the rest of your repo works, **object-level enforcement is expected**, not deferred.

---

At this point, Subsystem 7a has crossed from “review” into **mandatory hardening**.

We are still doing this **correctly and safely**:
- no design changes
- no behavior changes
- only enforcing already-locked global rules

---

## Next file to paste
`src/aletheia_forensis/archive/presentation.py`

After that, I will:
- complete the invariant map
- list **exact files requiring replacement**
- explain **why each change is mandatory**
- then proceed **one file at a time**, full-file replacements only, exactly per your rules

Paste `presentation.py` next.

---

## Original message c46a9110-2940-44b8-932a-06e15811c00f

### presentation.py — drill-down hardening findings (this clarifies determinism and exposes another manifest gap)

#### Determinism status: ✅ good at the presentation layer
- Both `build_archive_rows()` and `build_unresolved_rows()` **sort deterministically**.
- Resolved ordering key is stable and reasonable: `(identity_object_id, rendered_name or "", quality_object_id or "")`.
- Unresolved ordering key canonicalizes `reason_codes` via `sorted()` inside the key (good), and uses `related_object_ids` as-is.

**One small determinism tightening we’ll likely do later:** ensure `related_object_ids` ordering is deterministic at the object level (either sorted in `UnresolvedItemEntry` or sorted in `_unresolved_row_sort_key`). Right now, if upstream provides the same set in different orders, output ordering can differ. That’s fixable without design changes.

#### Governance hardening: ❌ toolchain manifest missing again
Same as earlier: presentation rows carry only evidence/policy snapshot IDs. If rows are part of persisted `ArchiveList`/`UnresolvedList`, and those are persisted artifacts, the artifact graph must carry `toolchain_manifest_id`. We can decide whether:
- rows also include `toolchain_manifest_id`, or
- lists/output include it and rows don’t.

Given your governance language (“all persisted artifacts must reference toolchain_manifest_id”), the safest interpretation is:
- every persisted object schema includes it.  
We need to check the JSON schemas to see what you intended (they’re authoritative for v1).

#### Metadata leak: `metadata` passes through untyped
- `ArchiveRow.metadata` is `Dict[str, Any]` and copies `ArchiveEntry.metadata`.
- Since `CatalogOutput.metadata` exists too, we must harden what “metadata” is allowed to contain and whether it affects IDs.

---

## We are now ready to start creating replacement files, but we need the remaining plumbing first

The next two files determine how the persisted artifact is assembled and where validation hooks exist:

## Next file to paste
`src/aletheia_forensis/archive/assemble.py`

---

## Original message 3169b475-26be-43a3-b6ab-009b5f877df0

### assemble.py — drill-down hardening findings (now we can start replacements)

This completes the functional chain:

`build_catalog()` → `CatalogBuildResult` → `assemble_catalog_output()` → `CatalogOutput`

and it confirms **exactly where we must enforce global governance**.

#### Determinism: ✅ assembled output is deterministic (given deterministic rows)
- Uses `build_archive_rows()` / `build_unresolved_rows()` which sort.
- No random, no I/O.

#### Snapshot binding: ✅ enforced twice
- It re-checks snapshot IDs on entries before composing output.
- Output objects also cross-check bindings in `output.py`.

#### Governance hard fail still missing: ❌ toolchain_manifest_id
Assembly is where the run-level manifest should be threaded into the persisted output artifact graph. Right now it is absent everywhere.

This is the cleanest point to add:
- `toolchain_manifest_id` argument to `assemble_catalog_output()`
- plumb into `ArchiveList`, `UnresolvedList`, `CatalogOutput`
- and ensure `ArchiveEntry`/`UnresolvedItemEntry` also carry it (so snapshot+manifest binding is universal)

---

# We are ready to create replacement files, but one last required input: schemas + existing tests

Before we change code, we need to look at the authoritative schemas and current tests so we don’t accidentally diverge from your intended v1 contract.

## Next file to paste (single file)
`src/aletheia_forensis/archive/tests/test_catalog_build.py`

After that, we’ll do:
- `test_catalog_assemble.py`
- `test_naming_renderer.py`
- then the JSON schemas (we can do those one-by-one too)

Once I see those, I will produce the first full-file replacement set, starting with the **minimum** changes required to:
1) add `toolchain_manifest_id` throughout persisted artifacts, and
2) harden determinism/order invariants where needed,
3) ensure schema hard-fails and tests prove it.

So: paste `test_catalog_build.py` next.

---

## Original message d4e83ce2-bf67-4303-8371-f1a5a1b818f1

Good. Now we have enough authoritative contract to start generating replacement files.

## What must be hardened (non-negotiable, matches your locked governance)

1) **Add `toolchain_manifest_id` to every persisted archive artifact**
   - Python objects: `ArchiveEntry`, `UnresolvedItemEntry`, `ArchiveList`, `UnresolvedList`, `CatalogOutput`
   - JSON schemas: `ArchiveEntrySchema_1.json`, `UnresolvedItemEntrySchema_1.json`, `ArchiveListSchema_1.json`, `UnresolvedListSchema_1.json`, `CatalogOutputSchema_1.json`
   - Assembly/build plumbing and tests.

2) **Enforce stop-state algebra at object layer**
   - Schema already enforces it for unresolved rows.
   - Python `UnresolvedItemEntry` should enforce it too (hard fail if invalid).

3) **Determinism tightening**
   - Canonicalize ordering for `related_object_ids` (sort or stable canonical tuple) so same set produces same output.
   - (Presentation already sorts rows, so this is the remaining leak.)

4) **ID payload hygiene**
   - Ensure ID payload includes the manifest binding and excludes unstable metadata influence (or constrain metadata).
   - Given the current ID is computed from `to_dict(include_id=False)`, we’ll remove `metadata` from the ID payload (keep it in the object and schema, but not identity-bearing).

That’s all implementation/hardening; no design changes.

---

# Next file to paste (last schema we need before writing replacements)
`src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json`