# Alternate branch versions

Recovery date 2026-12-15. Conversation 697fec86-4854-8327-a849-cd8f77356e01. Markdown blob `e855c52a4e9edeebd7b69df18157fa7699333962`, raw JSON blob `905c7c4f6c18999e7d55ab929b40a1ebfaaaab78`. Source messages preserved as historical evidence; no new authorization or execution.

## Source user message `7f0479d7-13c9-4fdb-805e-c1ab21b6d0d3`

.0

---

## Source assistant message `8f4644a1-b858-4131-9285-b49a8a04319c`

Absolutely. Below are **full-file replacements** for the **operator test suite** (the testing code), with **zero vagueness**.

Copy each file exactly as-is into the specified path.

---

## 1) `src/aletheia_forensis/operator/tests/test_operator_scope_validation.py`

```python
import pytest

from aletheia_forensis.operator.validate import validate_operator_scope_dict


def test_valid_operator_scope_passes():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_1", "identity_2"],
        "allowed_issue_types": ["DUPLICATE", "MISLABEL"],
    }
    validate_operator_scope_dict(scope)


def test_empty_identity_scope_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": [],
        "allowed_issue_types": ["DUPLICATE"],
    }
    with pytest.raises(Exception):
        validate_operator_scope_dict(scope)


def test_empty_issue_types_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["

---

## Source user message `9aa60f98-e93c-4dba-b7cc-eaaabc9b9aa1`

no vagueness, please give me the code for the testing

---

## Source user message `a25989ff-7dca-4bb1-8288-41a0781605bd`

freeze

---

## Source assistant message `c88ffb1a-acfa-4c36-b404-e9e1648e4d54`

✅ **Chat frozen.**

This conversation is now **closed and locked** for reference only.

- The **Subsystem 9a → 9b hand-off** you requested is complete.
- No further implementation, design, or hardening work should continue in this chat.
- All future work should proceed in **Subsystem 9b** using the hand-off block as the authoritative starting point.

When you’re ready, open the new 9b chat and paste the hand-off verbatim.

---

## Source assistant message `f28eb51b-faf5-4b2d-ac63-8255fe750b69`

Acknowledged. We proceed.  
No branching, no shortcuts.

---

## Subsystem 9a — Hardening Pass  
### **Step 1 (LOCK THIS FIRST): Operator Artifact Boundary**

We are going to **formally
