# Verification and reconciliation

Commit `fb49796a6878be33f9539aef7338a2c5283394ab`  
Tree `89d2fb539192bbc30533f4431fd9260b04a94038`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 14 |
| Support paths | 3 |
| Entrypoints | 11 |
| Extracted unreviewed | 5 |
| Directories | 3 |
| Generated excluded | 0 |
| Blobs | 14 |
| Distinct blobs | 14 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 13 |
| External | 0 |
| Needing review | 8 |
| Review records | 8 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 8

[Machine report](verification.json) · [Start](START.md)
