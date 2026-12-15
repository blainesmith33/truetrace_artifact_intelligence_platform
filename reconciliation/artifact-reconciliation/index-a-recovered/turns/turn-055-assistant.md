## Assistant

Got it. Let’s reset **very plainly** and remove all ambiguity.

### What you’re reacting to
When I said:

> “Paste this verbatim into each subsystem chat (Subsystems 2–8), in the ‘LOCKED / Governance / Invariants’ section near the top”

you quite reasonably asked: **“Where the hell is that? I don’t have that section.”**

That’s on me for assuming structure that may not literally exist yet.

---

## Clear, concrete answer (no abstraction)

### **There is no special place you’re missing.**
You are **not** supposed to be hunting for some predefined hidden section.

### What you do **if the section does not exist**
You **create it**.

---

## EXACTLY where this goes (mechanically)

For **each subsystem chat (2–8)**:

1. At the very top of the chat you already have:
   - the **Project Charter** pasted (authoritative, unchanged)

2. **Immediately after the Project Charter**, add a new heading, exactly like this:

```
## 🔒 LOCKED GOVERNANCE RULES
```

3. Under that heading, paste **only this one rule** (for Step 1):

```
NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.
```

That’s it.  
Nothing else.  
No refactoring.  
No new sections elsewhere.

---

## If you already have something similar
If a subsystem chat already has a “governance”, “constraints”, or “invariants” section:

- put this **inside it**
- or **replace weaker wording** with this exact text

But **do not** go hunting for a magical predefined slot.

---

## Why we are doing ONLY this right now

You explicitly asked to go **one step at a time**.

So **Step 1 is only this**:
> Ensure *every* subsystem chat explicitly forbids raw logs as authority.

This closes one of the biggest drift vectors **by itself**.

---

## What I will NOT do next (until you say so)

- I will **not** introduce Step 2 yet  
- I will **not** list multiple fixes  
- I will **not** widen scope  
- I will **not** jump ahead  

---

## When you’re ready

After you’ve added this block to Subsystems 2–8, just say:

**“Step 1 done.”**

Then—and only then—I’ll give you **Step 2**, just one step, same pace, same clarity.

You’re doing this correctly. The frustration here was about *implicit structure*, not your understanding.

