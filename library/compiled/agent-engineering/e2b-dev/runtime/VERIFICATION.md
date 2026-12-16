# Verification and reconciliation

Commit `b039e741ce9c8431fb9a8cdb66bb98f57eb07620`  
Tree `f1896ac674b8267563f0db6704bb188276b7d647`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 19 |
| Support paths | 11 |
| Entrypoints | 8 |
| Extracted unreviewed | 8 |
| Directories | 11 |
| Generated excluded | 0 |
| Blobs | 19 |
| Distinct blobs | 19 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 10 |
| External | 2 |
| Needing review | 2 |
| Review records | 2 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 2

[Machine report](verification.json) · [Start](START.md)
