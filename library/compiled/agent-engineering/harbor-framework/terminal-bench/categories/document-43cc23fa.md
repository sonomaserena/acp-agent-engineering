# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Contributing

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Terminal-Bench welcomes community contributions. This guide describes how Terminal-Bench manages issues and PRs and how to contribute in a way that is likely to be accepted.

## Releasing Terminal-Bench

res-8936340d2e7844f9c8b7 · 1 file · extracted · source excerpt

docs/RELEASING.md

A release publishes the tasks on \`main\` as a new dataset version, such as \`4.2.0\`.

## Reviewing Tasks for Terminal Bench 3

res-92630b3c8b002ca491a0 · 1 file · extracted · source excerpt

docs/REVIEWING.md

This guide describes how to review task PRs. Every task must pass automated checks and receive maintainer approval before merge.

## Separate Verifier Conversion Guide

res-4ad8553386fd02bc8d43 · 1 file · extracted · source excerpt

docs/SEPARATE\_VERIFIER\_CONVERSION.md

This guide describes how to convert a Terminal-Bench task from Harbor's shared verifier mode, where the verifier runs in the agent container after the agent finishes, to separate verifier mode, where the verifier runs in a fresh container and sees only declared artifacts plus any verifier-owned files.

## Task Review Automation

res-c5e9053937045eb78b29 · 1 file · extracted · source excerpt

docs/TASK\_REVIEW\_AUTOMATION.md

PRs that add or modify tasks go through automated checks on push and on-demand checks triggered by maintainers. Maintainers discuss feedback on the PR throughout the process, using check and trial results to guide the conversation. Results are posted as PR comments; lint findings appear as annotations on the PR's…

## task-guidelines.md

res-9045c8117cf3199599d4 · 1 file · extracted · source excerpt

docs/task-guidelines.md

1. Verifiable: the task must be checkable with a program that is all-but-guaranteed to detect errors and all-but-guaranteed to return "valid" for correct solutions. 2. Well specified: The problem description completely describes what the verification algorithm will look for. Nothing is left up to guessing. 3.…

