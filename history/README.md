# history/ — Imported historical records

This directory holds **original historical records** of the Pi Shadow V3 project, imported by task REPO-IMPORT-001 on 2026-12-16 under the Owner's publication decision recorded in [the task](../handoffs/chatgpt_to_claude/REPO-IMPORT-001_2026-12-16_import-v3-historical-baseline.md).

| Item | Meaning |
|---|---|
| [v3-baseline/](v3-baseline/) | 403 files copied byte-for-byte from the project's continuity working directory, keeping the original sub-folder names (`R10.12` ... `R10.25`, `Instruction`, `DRAFT_03_STAGED`, `DRAFT_04_STAGED`) and file names. Never edit these files. |
| [PROVENANCE_REGISTER.md](PROVENANCE_REGISTER.md) / [.csv](PROVENANCE_REGISTER.csv) | One entry per imported file (source ID, name, version/date, SHA-256, destination, transformation, verification), plus records examined but not imported, and duplicate content. |
| [MANIFEST_CROSSCHECK.md](MANIFEST_CROSSCHECK.md) | Comparison of the 44 historical hash manifests with the imported files; inconsistencies are preserved and unresolved. |

## How to read these records

- They are **historical evidence**, not current state. Every status word inside them (`OPEN`, `OWNER-ACCEPTED`, `NOT APPROVED`, ...) is what the document said when written. This repository does not re-assert them and no record was independently validated against a live system.
- The latest authority chain in the import is the Master Continuity `R10.25` ([file](v3-baseline/R10.25/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.25.md)) with its Current State and owner-decision record. Earlier Masters are retained as lineage; where Masters differ, the later revision is the later statement of the project, but this import does not resolve any conflict between records.
- Transcribed decisions are in [DECISION_LOG.md](../DECISION_LOG.md) (a separate layer); current repository state is in [CURRENT_STATE.md](../CURRENT_STATE.md); runtime/production state is `UNKNOWN` / `NOT VERIFIED`.
- The sources contain internal host identifiers and private working paths (for example the lab and production host addresses and a home-directory path). They are published unchanged under the Owner's decision; no credentials, keys or tokens were found (see the import report).
