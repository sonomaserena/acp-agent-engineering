# Verification and reconciliation

Commit `268ebb8ddc37c0548bb5942debab779152db9fdb`  
Tree `9d6aaf8760248d3c5f335ddaf5c2498e00378936`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 14 |
| Support paths | 5 |
| Entrypoints | 9 |
| Extracted unreviewed | 8 |
| Directories | 10 |
| Generated excluded | 0 |
| Blobs | 14 |
| Distinct blobs | 11 |
| Duplicate groups | 1 |
| Duplicate paths | 3 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 11 |
| External | 0 |
| Needing review | 3 |
| Review records | 3 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 3

[Machine report](verification.json) · [Start](START.md)
