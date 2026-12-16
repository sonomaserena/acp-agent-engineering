# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Architecture

res-140eef3ba41bdcf401d5 · 1 file · extracted · source excerpt

docs/architecture.md

This page explains how the repository is put together and why. It is for people who change the package, the shim, or the examples. To use the package, read the \[Sandbox documentation\](https://developers.cloudflare.com/sandbox/).

## Examples

res-42c9e8de9b02b38190aa · 1 file · extracted · source excerpt

docs/examples.md

This page explains how the examples in \`examples/\` are written, how to add one, and how to deploy one. Each example is a Worker that someone can deploy and use for one job, such as running a coding agent, previewing a web app, or backing up a directory. The examples are also where application policy lives, which…

## Releasing

res-c5175610592ce29ea849 · 1 file · extracted · source excerpt

docs/releasing.md

This page explains how a change reaches a release of \`@cloudflare/sandbox\`: how to describe it, how a maintainer publishes it, and what to do when a run fails.

## S3 mounts design

res-64ed23fd298275fe0161 · 1 file · extracted · source excerpt

docs/s3-mount-design.md

This page explains how \`S3Mount\` and \`S3Gateway\` work and why. For how to use them, see \[Mount an R2 bucket\](https://developers.cloudflare.com/sandbox/files/mount-an-r2-bucket/) and the \[S3Mount reference\](https://developers.cloudflare.com/sandbox/reference/s3-mounts/). For the wire format between the package and…

## Shim protocol

res-b0be431c2c48c62d9a8f · 1 file · extracted · source excerpt

docs/shim-protocol.md

This page describes how \`@cloudflare/sandbox\` and \`sandbox-shim\` talk to each other. The package starts the shim with \`exec()\` as \`/usr/local/bin/sandbox-shim &lt;command&gt; &lt;arguments&gt;\`, one process per operation. For why the shim exists, see \[Architecture\](architecture.md).

## Testing

res-c22885d97fa21ad974a3 · 1 file · extracted · source excerpt

docs/testing.md

This page explains how to check a change before you commit it: what each command runs, what it proves, and what it cannot prove.

