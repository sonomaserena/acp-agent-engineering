# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Develop the application locally

res-235f88cf1e04ae07fcaa · 1 file · extracted · source excerpt

DEV-LOCAL.md

1. Load the NBD (Network Block Device) kernel module: \`\`\`bash sudo modprobe nbd nbds\_max=64 \`\`\` Verify: \`lsmod \| grep nbd\` should show the module loaded.

## E2B Embed reference

res-983e84915748d73d1cb8 · 1 file · extracted · source excerpt

embed/docs/REFERENCE.md

The \[hub README\](../README.md) says what E2B Embed is and how to run it. This page holds the rest: what runs where and on which ports, logs and telemetry, the secrets, how images and pins are released, building templates, and the developer tooling. The 5 guides cover what differs on Compose, Terraform and Kubernetes.

