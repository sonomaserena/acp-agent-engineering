# Verification and reconciliation

Commit `ea2b4390ca588eb64503a4f0346ecc1f0bd2235a`  
Tree `b05ed4c074bcee1f091e90510f43d145047739a3`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 4 |
| Support paths | 3 |
| Entrypoints | 1 |
| Extracted unreviewed | 1 |
| Directories | 1 |
| Generated excluded | 0 |
| Blobs | 4 |
| Distinct blobs | 4 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 3 |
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
