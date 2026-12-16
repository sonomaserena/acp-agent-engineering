# Verification and reconciliation

Commit `0fbd95611bf483f2bc45f9bcc8aafe662d7bb86f`  
Tree `6ef944fad927e9afbf3ef077dbbd1ee6c30c0bbe`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 8 |
| Support paths | 1 |
| Entrypoints | 7 |
| Extracted unreviewed | 7 |
| Directories | 13 |
| Generated excluded | 0 |
| Blobs | 8 |
| Distinct blobs | 8 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 108 |
| External | 101 |
| Needing review | 101 |
| Review records | 101 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 101

[Machine report](verification.json) · [Start](START.md)
