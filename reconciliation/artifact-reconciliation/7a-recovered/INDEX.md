# Subsystem 7a — Recovered Full-File Replacements

Source conversation: TrueTrace/7a. Naming Conventions & Presentation_697fa96f-8bb8-8332-9991-dc4ed26ee0ba.md  
Conversation ID: 697fa96f-8bb8-8332-9991-dc4ed26ee0ba  
Source Markdown blob: 6af7e15106b6f8542ee7029fa22a90564b17574d  
Review date: 2026-12-14

## Extraction

Twelve assistant-issued full-file replacements were extracted verbatim from the active-branch Markdown transcript. These are preserved as 7a revisions; the user's initial source versions remain in the historical conversation and corresponding 6b recovery payloads. The replacements are not copied over the user's working tree.

## Recovered replacements

- 01 src/aletheia_forensis/archive/object.py (source line 3384; 7326 characters)
- 02 src/aletheia_forensis/archive/build.py (source line 3592; 7040 characters)
- 03 src/aletheia_forensis/archive/presentation.py (source line 3796; 4152 characters)
- 04 src/aletheia_forensis/archive/output.py (source line 3954; 5648 characters)
- 05 src/aletheia_forensis/archive/assemble.py (source line 4117; 2963 characters)
- 06 src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json (source line 4215; 1170 characters)
- 07 src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json (source line 4285; 1203 characters)
- 08 src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json (source line 4359; 1642 characters)
- 09 src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json (source line 4444; 1910 characters)
- 10 src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json (source line 4541; 794 characters)
- 11 src/aletheia_forensis/archive/tests/test_catalog_build.py (source line 4726; 4666 characters)
- 12 src/aletheia_forensis/archive/tests/test_catalog_assemble.py (source line 4875; 6094 characters)

## Handling

- Preserve these versions separately; do not overwrite prior 6b payloads.
- The 7a user-reported full-repository pytest pass and 51-directory/328-file tree are separate verification evidence.
- This extraction does not establish that runtime JSON Schema validation is invoked or that the final code conforms to every prior subsystem contract.
