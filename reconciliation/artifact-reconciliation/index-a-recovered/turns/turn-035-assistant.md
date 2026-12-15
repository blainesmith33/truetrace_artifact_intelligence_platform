## Assistant

You are correct: there is no code yet. I am not implying you should be “diffing code” or running tooling.

What I mean by “audit” here is a **spec-level forensic consistency check** of the *text contracts* you just updated in each subsystem chat. In projects like this, drift happens first in the written spec: a later section redefines a term, introduces a new state, or weakens an approval rule. Once that happens, code built later becomes inconsistent by design.

So the work now is purely **document hardening**: making sure each subsystem write-up is internally consistent and consistent with the global contracts.

### What you should do next (still no code)
Pick one subsystem chat (start with Subsystem 1) and we do this cycle:

1) You paste the current Subsystem text (or the sections you edited).  
2) I return:
   - **PASS/FAIL list** against the locked contracts
   - **exact replacement/insert blocks** (copy/paste) for any failures
   - any optional cleanups to reduce ambiguity

That is how we reach “crystal clear and flawless” before writing a single line of code.

### If you don’t want to paste full chats
Then just answer with a simple checklist result like:

- Subsystem 1: has EvidenceObject + PolicySnapshot + stop-states references (yes/no)
- Subsystem 2: has CutDescriptor + rejected hypotheses (yes/no)
- Subsystem 5: has approval invalidation rule (yes/no)

And I will generate only the missing text blocks.

### One important note
Because you already said you applied the patch info, I cannot verify what is actually in your chats unless you paste them (or at least the modified sections). Without seeing the text, I can only provide a checklist, not a verification.

If you want to proceed step-by-step right now: paste **Subsystem 1** (current version), and I will audit it and give you the exact hardened addendum (or confirm it is already perfect).

