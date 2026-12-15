## Assistant

Acknowledged. **Step 1 is complete.**

We will now proceed with **ONE step only**.

---

## **Step 2**
**Global rule to propagate everywhere:** **Schema Compatibility & Version Enforcement**

### What to add (single copy/paste block)
Post the following as a **new message** in each subsystem chat (Subsystems **2–8**), exactly as you did for Step 1.

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.
```

### Why this is Step 2 (and only Step 2)
This single rule:
- prevents silent forward/backward drift
- prevents “kind of works” parsing
- guarantees old conclusions remain trustworthy
- aligns every subsystem with the same evolution discipline

No other behavior is being changed in this step.

---

### Done criteria for Step 2
Step 2 is complete when Subsystems **2, 3, 4, 5, 6, 7, and 8** each contain that block as a new message.

When finished, say **“Step 2 done.”**  
I will then give you **Step 3** — and only Step 3.

