# V3-TERRITORY-010 — Completion report (follow-up to V3-TERRITORY-009)

**Task ID:** V3-TERRITORY-010
**Execution status:** COMPLETE
**Date:** 2026-12-20

This is an append-only correction. `handoffs/claude_to_chatgpt/V3-TERRITORY-009-REPORT.md` is unchanged. Starting branch `development/v3-build`, starting commit `9ef7e2da4693f0acc89dfebaa4a4414170d0256e` (equal to the remote head at the start and re-checked before commit); `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. No source, test, configuration, manifest, loader, result, state document or historical file was changed; only this file is added. No Lab, runtime, exchange endpoint or data was accessed.

## 1. Exact paths in the current source (copied from the files)

Blobs at the starting commit: `collectors/vision_inventory.py` `9079fe9b209453f3ef685f539204528ad5fde520`, `collectors/vision_5m_download.py` `e749a8c94856ab5a18a5fa034fc4af082d49c738`, `collectors/vision_1d_download.py` `ca98bd95479f52f116265c2b9a13ce2a6aa89896`.

| Role | File:line | Exact text |
|---|---|---|
| Producer writes | `collectors/vision_inventory.py:41` | `json.dump(inv,open('/tmp/vision/inventory.json','w'))` |
| 5m downloader reads | `collectors/vision_5m_download.py:13-14` | `OUT="<DATA_ROOT>/vision_5m"` and `inv=json.load(open(OUT+"/inventory_20261205.json"))` |
| 1d downloader reads | `collectors/vision_1d_download.py:14` | `inv=json.load(open("<DATA_ROOT>/vision_5m/inventory_20261205.json"))` |
| Downloader docstrings | `vision_5m_download.py:9`, `vision_1d_download.py:9` | `Input : inventory_20261205.json (from vision_inventory.py).` |

`<DATA_ROOT>` is the sanitized placeholder used in the published copies; the real absolute path is not in the repository. Both downloaders read the same file, `<DATA_ROOT>/vision_5m/inventory_20261205.json`. The producer's output name (`inventory.json`, no date) and directory (`/tmp/vision/`) differ from that input name and directory. The only link between them in the repository is the words "(from vision_inventory.py)" in the two downloader docstrings.

## 2. Is there an in-repository transfer step? No.

Methods actually run, all on the tracked tree at the starting commit (text files, including `history/`):

- `git grep -n -I -E "inventory\.json" HEAD -- .`, `"inventory_20261205"`, `"/tmp/vision"` and `"vision_inventory"`: the only code occurrences are the four lines in section 1 and the docstring lines; every other hit is in reports, reviews, state documents or task files.
- `git grep -n -I -E "shutil\.(move|copy)|os\.(rename|replace|symlink|link)|\bmv\b|\bcp\b|rsync|ln -s" HEAD -- collectors protocols/*.py data_contract audits '*.sh' '*.service'`: the `os.replace` calls found rename the downloaders' own `.tmp` files to their final archive names (and the same for the exchangeInfo snapshot); the `os.rename` calls in `data_contract/ledger_store.py` and `test_ledger_v3.py` concern ledger marker files. No hit moves, copies, renames or links `/tmp/vision/inventory.json` or `inventory_20261205.json`.
- The tracked `.sh`/`.service`/`.timer` files are only the exchangeInfo unit and timer, which do not mention the inventory.
- `git ls-files | grep -i "inventory.*json"`: no inventory JSON is committed.

**Conclusion:** no in-repository step connects the producer's output to either downloader's input. Whether a manual or external step exists (for example a copy performed outside the repository) is **NOT VERIFIED**; none is represented as fact.

## 3. Corrections to V3-TERRITORY-009

| Where in the 009 report | Earlier statement | Corrected statement |
|---|---|---|
| Section 3 table, row `collectors/vision_inventory.py`, "In-repo callers" | "none in repo; output `inventory.json` consumed by both downloaders" | No in-repo caller. It writes `/tmp/vision/inventory.json`. No code reads that file. The downloaders read `<DATA_ROOT>/vision_5m/inventory_20261205.json`; the link is only a docstring statement, and any transfer is NOT VERIFIED. |
| Same row, "Relation to observations" | "Defines the discovered archive population (basis of S5/S6)" | The script lists remote archives and writes a file. That its output became the file the downloaders read, or the basis of S5/S6, is NOT VERIFIED from repository code (see section 4). |
| Table rows for the two downloaders, "Inputs → outputs" | "every inventory symbol-month" / "keys derived … from the 5m inventory" | They download the symbol-months listed in `inventory_20261205.json` (whose content is not in the repository) that have both a zip and a `.CHECKSUM` entry; the 1d keys are derived from those entries by string replacement. The file's relation to the producer is as in section 1. |
| Section 2.1 | (acquisition paths described without stating the inventory link) | Unchanged except that no producer→consumer connection for the inventory file is demonstrated in repository code. |
| "Discovered defects", `vision_inventory.py` bullet | "writes to a hard-coded `/tmp/vision/inventory.json`, while the downloaders read `inventory_20261205.json` from the data directory; the move between them is not in any script" | Correct as a description, but the table and section 2.1 contradicted it. The consistent account is the one in sections 1–2 here: the paths differ and no in-repository move exists. |

Related statement outside 009 (noted, not edited): V3-TERRITORY-007 report line 130 says the "dependency chain found" is `vision_inventory.py` → `vision_*_download.py` (inventory JSON) and its table row says "every symbol in `inventory_20261205.json` on the data volume (not in repo)". The second wording is accurate (the file is the downloaders' input and is not in the repository); the first overstates the chain in the same way as 009. The V3-TERRITORY-004 report's own wording already marks the inventory JSON as NOT VERIFIED.

## 4. Reassessment of the two claims named in the task

1. **"`vision_inventory.py` output is consumed by the two downloaders."** Not demonstrated by repository code. The downloaders consume a file at a different path and under a different name; the connection rests on their docstrings only. Status: **NOT VERIFIED** (no in-repository evidence either way for a manual transfer).
2. **"It defines the current acquisition population."** The acquisition population of each downloader is, by code, whatever `<DATA_ROOT>/vision_5m/inventory_20261205.json` contains. That content is not in the repository, so the population cannot be read from the repository, and its identity with the producer's output is NOT VERIFIED. What the repository does evidence about the downloaded population is indirect: `data_contract/build_symbol_month_contract.py` builds its symbol set from a `glob` of the downloaded 5m archives (`build_symbol_month_contract.py:56`), and S6 has 910 symbols; this evidences what archives existed on the data volume when S6 was built, not the content of the inventory file. The manifest's phrase "according to the archive inventory used on 2026-12-05" (`data_contract/observation_territory_v1.json`, `membership_rule`) refers to that unseen file and stays as stated; it is not made more or less verified by this report.

No Owner policy decision is made or implied. The classification of S5/S6-basis producers under DL-021, left open in the 009 review, is not touched.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-TERRITORY-010-REPORT.md
```

## Commit SHA

The report is committed alone; its SHA is read from the branch. Diff check before commit: only this file is staged.

## Tests and their actual results

None required (documentation-only). Checks run are the `git grep`, `git ls-files` and file-reading commands listed in section 2.

## Discovered defects

No new defects beyond the 009 report's inventory-script items (hard-coded `/tmp` output path; docstring/path mismatch).

## Outstanding risks

Any manual or external step between the producer and the downloaders is NOT VERIFIED; the content of `inventory_20261205.json` is not in the repository.

## Recommended next step

ChatGPT's independent review; then close V3-TERRITORY-009 if the corrected account is accepted.
