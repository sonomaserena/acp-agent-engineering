# Verification and reconciliation

Commit `ae0bb3cba85a11e845ef15ec77f4d8177597421a`  
Tree `69a148cc21aa4b222b9fa6b74656c627e717ec61`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 63 |
| Support paths | 9 |
| Entrypoints | 54 |
| Extracted unreviewed | 54 |
| Directories | 8 |
| Generated excluded | 0 |
| Blobs | 63 |
| Distinct blobs | 63 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 58 |
| External | 3 |
| Needing review | 4 |
| Review records | 4 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 3
- needs description — 1

[Machine report](verification.json) · [Start](START.md)
