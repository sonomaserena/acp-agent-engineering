# Verification and reconciliation

Commit `1f0e883c231b34b88829adf9c1a0e760e9c736ba`  
Tree `835f7e94f05374ac909580fc470a9be172353006`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 10 |
| Support paths | 5 |
| Entrypoints | 5 |
| Extracted unreviewed | 5 |
| Directories | 7 |
| Generated excluded | 0 |
| Blobs | 10 |
| Distinct blobs | 10 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 7 |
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
