# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## AIR extensions in claude-agent-acp

res-42ebdbf9a033893f8c04 · 1 file · extracted · source excerpt

docs/air-extensions.md

This document is the wire contract of the JetBrains AIR extensions that \`claude-agent-acp\` implements. It describes only this adapter.

## Model Configuration

res-770ebe5a06abf39b9539 · 1 file · extracted · source excerpt

docs/model-configuration.md

When using claude-agent-acp with alternative providers (e.g. AWS Bedrock), model IDs differ from the direct Anthropic API. The \`CLAUDE\_MODEL\_CONFIG\` environment variable lets you configure model overrides and availability at the deployment level.

## Read a stored session

res-e883addbe61abe2b5016 · 1 file · extracted · source excerpt

docs/session-read.md

An ACP v1 or v2 client can poll \`\_session/read\` while a terminal continues a Claude conversation. The adapter reads the transcript and its recorded subagents from disk. Claude Code and MCP servers stay in the writer process. The read sends ordinary \`session/update\` notifications and ends with a response.

## Releases

res-94fd84d8893cd91cd0c7 · 1 file · extracted · source excerpt

docs/RELEASES.md

Releases are automated by \[release-please\](https://github.com/googleapis/release-please) in \[\`.github/workflows/publish.yml\`\](../.github/workflows/publish.yml). Every push to \`main\` re-computes the next version from the conventional commit messages and keeps a single release PR open, titled \`chore(main): release…

## Session rewind

res-d4e4b6de48251cb21824 · 1 file · extracted · source excerpt

docs/session-rewind.md

AIR clients can still call the older \[\`\_session/rewind\`\](air-extensions.md#session-rewind) extension on ACP v1, which refuses where this method stops work.

## Subagent sessions

res-93a6510fc99e472c13bf · 1 file · extracted · source excerpt

docs/subagent-sessions.md

A client that declares \`clientCapabilities.subagents\`, other than JetBrains AIR, gets each Agent or Task subagent as its own child session, following ACP's \[subagents\](https://agentclientprotocol.com/protocol/v1/subagents):

