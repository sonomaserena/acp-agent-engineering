# Verification and reconciliation

Commit `09781e83a0ff0367b7df591ceb21ad9562d0e229`  
Tree `10720810135de4b9efc2157aac77170b39c23f2d`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 93 |
| Support paths | 26 |
| Entrypoints | 67 |
| Extracted unreviewed | 20 |
| Directories | 28 |
| Generated excluded | 0 |
| Blobs | 93 |
| Distinct blobs | 90 |
| Duplicate groups | 3 |
| Duplicate paths | 3 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 1 |
| Resources | 71 |
| External | 1 |
| Needing review | 51 |
| Review records | 51 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 49
- unclassified file format — 1

[Machine report](verification.json) · [Start](START.md)
