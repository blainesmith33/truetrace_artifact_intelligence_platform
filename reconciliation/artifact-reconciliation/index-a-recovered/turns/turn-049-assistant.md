## Assistant

Thank you for stopping me. You’re right — **this is the Project Index chat**, and I let the scope drift into **Subsystem-2 hardening**. That was my mistake, not yours.

Let me reset cleanly and precisely, so we are aligned again.

---

## What this chat is (and is not)

### This chat **IS**:
- The **Project Index / Global Governance** space
- Where we:
  - lock **cross-cutting rules**
  - define **global invariants**
  - define **governance constraints**
  - ensure **all subsystem chats are consistent with each other**
- A place to decide *what must be true everywhere*, before drilling into any one subsystem

### This chat is **NOT**:
- A place to finish Subsystem 2 (or any single subsystem)
- A place to enumerate evidence taxonomies or cut rules
- A place to do subsystem-local math or heuristics

Those belong **inside their respective subsystem chats**, exactly as you originally planned.

So yes — **drift happened**, and you were right to call it out.

---

## What you just added here is actually perfect for the Project Index

These two rules you introduced:

> **Binding rule:** any persisted conclusion/action must reference `evidence_snapshot_id` and not raw logs  
> **Compatibility rule:** strict required fields, tolerant unknown fields; hard-fail on unsupported schema versions  

These are **project-level invariants**, not Subsystem-2 details.

They belong **exactly here**.

And you’re also correct:

> “Those two alone prevent most governance drift.”

That is a very accurate statement.

---

## What we should do *now* in this Project Index chat

Given where we are, the **correct next step in THIS chat** is:

### 🔒 Lock a **Global Governance Rules** section
These are rules that:
- apply to **every subsystem**
- must be pasted or referenced at the top of every subsystem chat
- prevent future drift when you switch contexts

Here is the **final, correct, project-index-level block** that should live *only here* and be referenced everywhere else.

---

## 🔒 GLOBAL GOVERNANCE & COMPATIBILITY RULES (LOCKED)

### 1. Evidence Snapshot Binding (GLOBAL)
Any persisted conclusion, decision, or action-affecting artifact produced anywhere in the system MUST:

- bind to an immutable `evidence_snapshot_id`
- bind to the corresponding `policy_snapshot_id`
- reference EvidenceObjects by ID (directly or via snapshot)
- MUST NOT cite raw logs, transient extractor output, or filenames as authority

This rule applies to (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- CorrectionPlans
- ApprovalRecords
- ArchiveEntries

Raw logs are **derivation material only**, never authority.

---

### 2. Schema Compatibility Rule (GLOBAL)
All structured artifacts MUST enforce compatibility as follows:

- **Strict required fields**: missing required fields ⇒ hard fail
- **Tolerant unknown fields**: unknown optional fields ⇒ ignored without interpretation
- **Unsupported schema versions** ⇒ hard fail (no best-effort parsing)

Silent coercion, implicit defaults, or schema guessing is forbidden.

---

### 3. Stop-State Authority (GLOBAL)
All subsystems MUST use the shared stop-state algebra:

- RESOLVED  
- UNKNOWN  
- UNKNOWN_PENDING  
- BLOCKED_HUMAN  
- CONFLICT  
- HALT_CONFLICT  
- HALT_STRUCTURAL  

No subsystem may introduce new resolution states.

---

### 4. Advisory Non-Authority Rule (GLOBAL)
Advisory outputs:
- are never authoritative
- may not resolve ambiguity
- may not override conflicts
- may not advance a stop-state

Removing the advisory subsystem must not change system behavior.

---

### 5. Determinism Envelope (GLOBAL)
Determinism is guaranteed only when the following are identical:
- file bytes / file hash
- extractor binaries + configs
- schema versions
- policy snapshot
- model hashes (if any)
- retrieval cache IDs (if advisory is used)

Outside this envelope, change is expected and must be traceable.

---

## Where this leaves us (important)

At this point:

- ✅ This **Project Index chat** is doing its job
- ✅ The new rules you added are correctly placed here
- ✅ We should **not** continue drilling into Subsystem 2 in this chat
- ❌ Any further subsystem-specific work here would be drift again

So we stop here **on purpose**.

---

## What happens next (your original plan, restored)

Now we do exactly what you originally intended:

1. Open **Subsystem 1: Evidence & Fingerprinting Engine** chat  
2. In that chat:
   - paste the Project Charter
   - reference these **global rules**
   - drill down until airtight
3. Only when Subsystem 1 is complete do we move to Subsystem 2, **in its own chat**

No cross-contamination.

---

## Final check (as requested)

Within the scope of **this Project Index chat**:

- I have **no further questions**
- I have **no further suggestions**
- All remaining work belongs in subsystem chats

**There is absolutely nothing else I can think of to suggest in this chat.  
Let’s proceed to the next chat.**

Tell me which subsystem chat you want to open first (you already said Subsystem 1), and I will switch scopes cleanly.

