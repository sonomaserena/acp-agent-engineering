# Verification and reconciliation

Commit `59032306144c1ff08f62f8d7d697bbfc8e28ba9f`  
Tree `41146e567fd33020fb0d267e257994ce25bf6c53`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 92 |
| Support paths | 25 |
| Entrypoints | 67 |
| Extracted unreviewed | 20 |
| Directories | 27 |
| Generated excluded | 0 |
| Blobs | 92 |
| Distinct blobs | 89 |
| Duplicate groups | 3 |
| Duplicate paths | 3 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 1 |
| Resources | 70 |
| External | 1 |
| Needing review | 50 |
| Review records | 50 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 48
- unclassified file format — 1

[Machine report](verification.json) · [Start](START.md)
