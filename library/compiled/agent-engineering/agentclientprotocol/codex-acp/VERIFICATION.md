# Verification and reconciliation

Commit `338fd877f0c814e227f4c6d60b56b353bb715241`  
Tree `49e7838033cc6dfad909b9e60863a110180c6426`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 46 |
| Support paths | 1 |
| Entrypoints | 45 |
| Extracted unreviewed | 24 |
| Directories | 6 |
| Generated excluded | 0 |
| Blobs | 46 |
| Distinct blobs | 46 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 46 |
| External | 1 |
| Needing review | 22 |
| Review records | 22 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 21

[Machine report](verification.json) · [Start](START.md)
