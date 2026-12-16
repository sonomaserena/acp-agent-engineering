# Verification and reconciliation

Commit `d27457aecc5f0e93f5fda9e6c6eeb023a1032731`  
Tree `895ff7cedbf00464e09eca9067314d33c9b87b6f`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 26 |
| Support paths | 1 |
| Entrypoints | 25 |
| Extracted unreviewed | 6 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 26 |
| Distinct blobs | 26 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 29 |
| External | 4 |
| Needing review | 23 |
| Review records | 23 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 4
- needs description — 19

[Machine report](verification.json) · [Start](START.md)
