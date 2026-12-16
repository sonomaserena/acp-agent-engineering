# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## E2B Embed

res-a8aadf5a78ee7a14f62a · 1 file · extracted · source excerpt

embed/README.md

Choose the setup that fits what you already have.

## E2B Runtime

res-b335630551682c19a781 · 2 files · extracted · source excerpt

README.md

E2B Runtime is the complete backend that powers \[E2B Cloud\](https://e2b.dev/?utm\_source=github&amp;utm\_medium=referral&amp;utm\_campaign=readme&amp;utm\_content=runtime): the control-plane API, the per-node orchestrator that drives Firecracker, the agent that runs inside every VM, the edge router for sandbox traffic, and the…

## envd

res-81cf58b031a71bffa959 · 3 files · extracted · source excerpt

packages/envd/README.md

Daemon that runs inside a sandbox that allows interacting with the sandbox via calls from the SDK.

## Orchestrator

res-d64a7f63fa56d9d22a46 · 1 file · extracted · source excerpt

packages/orchestrator/README.md

The dummy orchestrator (\`cmd/dummy-orchestrator\`) runs the same status machine; \`STATE\_DIR\` gives it the record file (the directory is created when missing) and \`MAX\_SANDBOXES\` its sandbox limit.

## Resource IDs at HTTP boundaries

res-505a5be92e773a058e74 · 6 files · extracted · source excerpt

packages/shared/pkg/apiid/README.md

The existing \`pkg/id\` codecs remain unchanged. These structs are HTTP input values; database and domain functions can continue taking \`uuid.UUID\`.

## Shared sandbox types

res-33cedff6008d6171e8e0 · 4 files · extracted · source excerpt

packages/shared/pkg/sandboxtypes/README.md

This package owns \`RuntimeMetadata\`, \`SandboxType\`, and \`EgressClass\`, including identity logging and the empty-type fallback to a regular sandbox. It contains no worker resources, network initialization, or VM lifecycle management.

