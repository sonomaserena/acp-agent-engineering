# Verification and reconciliation

Commit `5afb00236b93ac6113859c0fc0edb2ea27ba6232`  
Tree `787b95924c7ed5c97b7b52b63d0ac372389cf3de`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 15 |
| Support paths | 9 |
| Entrypoints | 6 |
| Extracted unreviewed | 6 |
| Directories | 8 |
| Generated excluded | 0 |
| Blobs | 15 |
| Distinct blobs | 10 |
| Duplicate groups | 3 |
| Duplicate paths | 5 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 8 |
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
