# Verification and reconciliation

Commit `47e607cfe8313038d3bec33fd592abe88627bdec`  
Tree `71725eeeff13c1434ddb9c4dc9416bc8796be67e`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 79 |
| Support paths | 1 |
| Entrypoints | 78 |
| Extracted unreviewed | 7 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 79 |
| Distinct blobs | 79 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 78 |
| External | 0 |
| Needing review | 71 |
| Review records | 71 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 71

[Machine report](verification.json) · [Start](START.md)
