# Verification and reconciliation

Commit `2ae14f28f06e9d15fe93cd154d95a1d128827862`  
Tree `33ea85556454d9c9143653e15b405d41fcc8bd81`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 70 |
| Support paths | 9 |
| Entrypoints | 61 |
| Extracted unreviewed | 59 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 70 |
| Distinct blobs | 69 |
| Duplicate groups | 1 |
| Duplicate paths | 1 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 61 |
| External | 0 |
| Needing review | 2 |
| Review records | 2 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 2

[Machine report](verification.json) · [Start](START.md)
