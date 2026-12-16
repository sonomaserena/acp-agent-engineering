# Verification and reconciliation

Commit `4d9a141316c13093e78a433b20fcb1720ac85655`  
Tree `5eeb9dca0eb28e4deb2fd90a249f207d2dc04cf2`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 18 |
| Support paths | 5 |
| Entrypoints | 13 |
| Extracted unreviewed | 13 |
| Directories | 8 |
| Generated excluded | 0 |
| Blobs | 18 |
| Distinct blobs | 18 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 15 |
| External | 1 |
| Needing review | 2 |
| Review records | 2 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 1

[Machine report](verification.json) · [Start](START.md)
