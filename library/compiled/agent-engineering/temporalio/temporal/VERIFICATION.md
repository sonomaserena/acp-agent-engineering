# Verification and reconciliation

Commit `afaf848629885b532c4a0047bfc1ff03b8f473dc`  
Tree `d4e85365ca123bb62f31a6e529fdd1ece5b8f4bc`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 56 |
| Support paths | 37 |
| Entrypoints | 19 |
| Extracted unreviewed | 19 |
| Directories | 7 |
| Generated excluded | 0 |
| Blobs | 56 |
| Distinct blobs | 56 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 23 |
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
