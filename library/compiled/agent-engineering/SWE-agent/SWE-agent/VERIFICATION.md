# Verification and reconciliation

Commit `e72bc8e3df97f846a5a77e4a1e32de42562cc849`  
Tree `9f6e1896be5de13cdd6f48c49d3b452039aa7713`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 32 |
| Support paths | 11 |
| Entrypoints | 21 |
| Extracted unreviewed | 21 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 32 |
| Distinct blobs | 31 |
| Duplicate groups | 1 |
| Duplicate paths | 1 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 25 |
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
