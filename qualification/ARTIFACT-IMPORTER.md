# Dot Cloud artifact importer — bounded qualification pilot

This is a manual-only transport test for the 31 generated files from the public `modelcontextprotocol/ext-tasks` pilot at `09781e83a0ff0367b7df591ceb21ad9562d0e229`. It is not an acquisition workflow, a redistribution approval or a production library. No private compiler source or execution logs belong in the inbox. Based on the archive path and raw-blob safeguards in A Common Place's existing `.github/scripts/extract_zips.py` and `.github/workflows/extract-zips.yml`, but never automatically scans or writes to main.

## Owner-controlled steps

1. Review and merge the importer implementation into Agent Engineering's main. No workflow automatically runs on merge.
2. After confirming public redistribution of the generated library is appropriate, upload only `ext-tasks-knowledge-pilot.zip` to `qualification/inbox/ext-tasks-knowledge-pilot.zip` on a separate branch named `chat/dot-cloud-pilot-inbox`. The expected archive SHA-256 is `03778915efed4e63763daa875e27af6ecde403a7863600e66f08a863297b8c80`. Do not upload the original Momo evidence ZIP to the public repository.
3. From Actions, run **Dot Cloud artifact qualification pilot** on main with the exact 40-character inbox commit. The workflow fetches only that branch and fails if its tip differs, verifies the pinned archive and every output hash, runs eight tests, and stages raw Git blobs without filters. It publishes a run-specific qualification branch, not main. The archive itself is not committed to the output branch.
4. Independently compare all 31 committed blob hashes and paths with the original, then separately review source acquisition and federation integration. Do not merge the generated pilot or index it as an active holding until those gates are satisfied.

The workflow uses a standard hosted Linux runner and a repository-scoped workflow token; no AI API calls, new secrets, external services, scheduled jobs or stored credentials are required. Standard hosted runners are free for public repositories per GitHub documentation. Repository settings may still prevent workflow runs or pushes. Do not change protections or permissions to bypass a refusal.

The importer is intentionally pinned to this single archive and source commit. Generalized multi-repository acquisition and bulk transport are separate future work. No compiler execution occurs in the importer. Local validation passed eight tests against the actual sanitized archive. The hosted workflow itself has not been dispatched or qualified.
