# Verification and reconciliation

Commit `5f63cce454cf6646958b2df43c0fde30875a8670`  
Tree `cf58c30d234e53fd7d9052c56aacd41e1922e33d`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 10 |
| Support paths | 2 |
| Entrypoints | 8 |
| Extracted unreviewed | 6 |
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
| Unknown files | 1 |
| Resources | 20 |
| External | 11 |
| Needing review | 14 |
| Review records | 14 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 11
- needs description — 3
- unclassified file format — 1

[Machine report](verification.json) · [Start](START.md)
