# Rights and publication notes: acp-agent-engineering

Every snapshot here was acquired only after its license was checked, and each keeps its upstream license files exactly where upstream put them. The license column in the [README](README.md) and the `license_evidence` column of the [ledger](extracted/AGENT-ENGINEERING.PROVENANCE.tsv) say which file grants what. No snapshot here is under terms that forbid redistribution. Material whose terms did forbid it was left out at acquisition and is listed below.

## Conditions that travel with the files

Most snapshots are MIT or Apache-2.0. These parts carry conditions that matter if you adapt or republish them:

| Material | Terms | What reuse requires |
| --- | --- | --- |
| R06 Best of Agent Harnesses (whole snapshot) | CC-BY-SA-4.0 | Attribution; adaptations under the same license |
| R02 `skills/osint-investigation/` | CC-BY-SA-4.0 (its own LICENSE.txt) | Attribution; share-alike |
| R14 `docs/media/pcba-engineering/` and the `libresolar-bms` and `opulo-ftp` test fixtures | CC-BY-SA-4.0 | Attribution; share-alike |
| R14 `plugins/physical-engineering/references/pip/controller/firmware/` | GPL-3.0-or-later (per its THIRD_PARTY_NOTICES.md and COPYING) | Source availability and the same license for derivatives |
| R04 `codex-rs/vendor/bubblewrap/` | LGPL (GNU Library GPL) | Keep the notice; library terms for modified copies |
| R17 `docs/`, R19 and R20 documentation | CC-BY-4.0 | Attribution |
| Fonts: R16 `skills/canvas-design/canvas-fonts/` (54 files), R04 Unifont, R21 Geist, R10 JetBrains Mono build output | SIL Open Font License 1.1 | Keep the license with the fonts; don't sell the fonts on their own |

Keeping the files verbatim, with their license files in place, meets these conditions for this repository.

## Upstream attribution gaps

These are recorded, not fixed, because the snapshots must stay byte-identical to upstream:

- R16 `skills/canvas-design/canvas-fonts/InstrumentSerif-Regular.ttf` and `InstrumentSerif-Italic.ttf` have no license file of their own. Every other font family there has its OFL file.
- R10 `hashi/static/dist/assets/` bundles five JetBrains Mono font files (OFL) without the OFL text beside them.
- R04's `third_party/voice/NOTICE.md` describes the GStreamer, GLib and other native libraries bundled in Codex *release packages*, with their license texts in `third_party/voice/licenses/`. The binaries themselves are not part of this source tree.

## Left out at acquisition

These parts were never copied because they carry no license grant or forbid redistribution. They remain available upstream at the pinned commits:

- **R13 OpenAI Plugins:** 20 licensed subtrees imported: 8 whole plugins with plugin-level MIT/Apache-2.0 and 12 skills with skill-level grants. Not imported: 49 plugins with no license file, the unlicensed remainder of 6 partly licensed plugins, root files and marketplace manifests (no grant), plugins/figma (Figma Developer Terms) and plugins/public-equity-investing/skills/earnings-preview (proprietary, internal use only).
- **R15 OpenAI Skills:** 36 licensed skills imported. Not imported: 8 Figma skills (Figma Developer Terms) and root README, contributing.md and .gitignore (no grant). skills/.system/skill-creator is tree-identical to the existing OpenAI Skill Creator extraction.
- **R16 Anthropic Skills:** 17 Apache-2.0 skills and THIRD_PARTY_NOTICES.md imported. Not imported: skills/doc-coauthoring and root README, spec, template and .claude-plugin (no grant). Same commit as PI-002 in the phonesthetic review.
- **R21 LiteLLM:** litellm/enterprise omitted (210 files; BerriAI Enterprise License forbids copying and distribution). The symlink litellm/proxy/enterprise now points at the omitted directory.
- **R01 Fable Mode and R07 Awesome Agent Harness:** No license anywhere in either repository. They are links only, in A Common Place.

R21's `litellm/proxy/enterprise` symlink therefore points at a folder that isn't here. This is expected and recorded in the ledger.

## Compiled libraries

The libraries under `library/compiled/` are generated from these sources. They repeat titles, descriptions, short excerpts and file paths, so each carries the same license and attribution as its source repository. The reviewed one-sentence descriptions in their `enrichment.json` files are curator-authored.

## Publication status

This repository is public, as created by its owner. Every snapshot is also public upstream at the same commit.

## Curator-authored files

`README.md`, `AGENTS.md`, `CLAUDE.md`, `RIGHTS.md` and `satellite.json` were written for A Common Place, and the ledger and register are copies of its records. No license has been assigned to them. That is the owner's decision.

## Not legal advice

This is a curator's record of what the files say about themselves, checked on 2026-12-16. It is not a legal opinion. Where terms are uncertain, the uncertainty is stated rather than resolved.

## Execution research register

The twenty-four execution research snapshots have their own rights record: [catalog/execution-research/RIGHTS.md](catalog/execution-research/RIGHTS.md), with license evidence at each pinned commit and an omission list per entry under `catalog/execution-research/evidence/`. Each is a selection of unchanged upstream files, not a full tree. Points worth knowing before reuse:

- **EX-07 Serena:** only SolidLSP (`src/solidlsp/`, MIT, with SPDX headers on every file) was taken. The Serena application is GPL-3.0-or-later and was left out. Its GPL text is present only because upstream's `LICENSES/` folder is kept whole.
- **EX-23 Langfuse:** MIT outside its enterprise directories. Nothing under `ee/`, `web/src/ee/`, `worker/src/ee/` or `packages/shared/src/server/ee/` was copied.
- **EX-24 MCP Inspector:** code under the Apache-2.0/MIT transition. Documentation is CC-BY-4.0 and needs attribution.
- **EX-14 MCP Tasks extension:** the branding image `public/mcp.png` was left out.
- **EX-03 Sandbox SDK:** upstream's root LICENSE is a symlink. The license file it points to, `packages/sandbox/LICENSE`, is kept instead.
- **EX-21 TUA-Bench:** CC-BY-NC-4.0. No files were copied; it is a pinned link only, pending a use-specific review.
