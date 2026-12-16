# Verification and reconciliation

Commit `3be1959ccd92f18450ef09c590546d0aa3fce528`  
Tree `92582377acadec833626bf5703f2b70c0a366b76`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 22 |
| Support paths | 1 |
| Entrypoints | 21 |
| Extracted unreviewed | 15 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 22 |
| Distinct blobs | 22 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 23 |
| External | 2 |
| Needing review | 8 |
| Review records | 8 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 2
- needs description — 6

[Machine report](verification.json) · [Start](START.md)
