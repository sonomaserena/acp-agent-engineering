# Verification and reconciliation

Commit `20a9a051cf18699dbcb621da55ebf269f28cdcb3`  
Tree `fe0b8851f6a777c57a2de6a1cdc89c09c6ea2bb4`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 40 |
| Support paths | 1 |
| Entrypoints | 39 |
| Extracted unreviewed | 10 |
| Directories | 11 |
| Generated excluded | 0 |
| Blobs | 40 |
| Distinct blobs | 40 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 39 |
| External | 0 |
| Needing review | 29 |
| Review records | 29 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 29

[Machine report](verification.json) · [Start](START.md)
