# Subsystem 6b — Corrective Payload Versions

Source conversation: `697f158e-8764-8328-816a-92e56734f455`

These files preserve later full-file replacements or corrective versions separately from the 19 first-issued payloads in `initial/`. They are historical variants, not a claim that every version was applied successfully.

| Recovered path | Original source file / role | Source position |
|---|---|---:|
| `01_ids_local_blake3.py` | `archive/ids.py`, replacing the nonexistent `aletheia_forensis.ids.blake3_hex` import with direct BLAKE3 + canonical JSON | 5575 |
| `02_build_without_stop_states.py` | `archive/build.py`, removes invalid `STOP_STATES` import | 4941 |
| `04_output_without_global_validator.py` | `archive/output.py`, removes unsupported global validator import/calls | 7326 |
| `05_assemble_snapshot_checks.py` | `archive/assemble.py`, checks entry snapshot/policy IDs before assembly | 7600 |
| `06_naming_renderer_policy_attempt.py` | `archive/naming.py`, intermediate dict-based renderer attempt | 10028 |
| `07_naming_renderer_exception_final.py` | `archive/naming.py`, final recorded renderer version with `RenderFailure(Exception)` | 11360 |
| `08_object_no_validator_complete.py` | `archive/object.py`, complete object version after validator removal | 7110 |

The initial extraction fragment mistakenly captured a 61-character import snippet as a full object file; that fragment was removed and replaced by the complete 08 object payload.
