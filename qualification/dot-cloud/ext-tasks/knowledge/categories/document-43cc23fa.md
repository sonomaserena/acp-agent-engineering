# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Add Tasks to an MCP client

res-7bde277383536dbb0428 · 1 file · extracted · source excerpt

typescript/getting-started.md

Start with a connected \`Client\` from \`@modelcontextprotocol/client\`. Create one task-enabled session for that connection:

## Code of Conduct

res-ffdbe3a1e7ee93cacfc0 · 1 file · extracted · source excerpt

CODE\_OF\_CONDUCT.md

This repository follows the same Code of Conduct as the main Model Context Protocol project.

## Contributing

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

This repository follows the same contributing guidelines as the main Model Context Protocol project.

## Handle application input and recover tasks

res-6399ea7594f063bfd3b8 · 1 file · extracted · source excerpt

typescript/client/input-and-recovery.md

A long-running tool may pause to ask your application for something: user approval, a model response, or a list of roots. Add one input handler to the session, and the package routes each request back to the execution that caused it.

## Integrate adapters and schemas

res-430e558f8e2ee40a99fe · 1 file · extracted · source excerpt

typescript/adapters-and-schemas.md

Use these APIs for V2 raw dispatch, custom transports, tool declarations, runtime codecs, and versioned wire schemas.

## Migrate an MCP SDK client

res-f2be54a6e6b214faaee0 · 1 file · extracted · source excerpt

typescript/migrating-from-the-sdk.md

This guide starts with an MCP TypeScript SDK client that calls tools and handles elicitation and sampling. Each step keeps that behavior while adding Tasks.

## Observe and control execution

res-576c395138557a07504a · 1 file · extracted · source excerpt

typescript/client/execution.md

const execution = await session.callTool("render-report", { accountId: "acct-42", });

## Overview

res-f23678b4c439fd130355 · 1 file · extracted · source metadata

index.md

MCP Tasks lets servers return durable poll handles instead of blocking on long-running tool calls. Clients poll for progress, provide mid-flight input, and retrieve results after reconnecting.

## Receive 2025-11-25 Tasks requests

res-7498443907d4969d9e3b · 1 file · extracted · source excerpt

typescript/receiver.md

const receiver = bindTaskReceiver(client, { methods: { "sampling/createMessage": true }, sampling: async (request, { signal }) =&gt; { return runSampling(request.params, { signal }); }, });

## Security Policy

res-f6ed156e4bf5c7916806 · 1 file · extracted · source excerpt

SECURITY.md

This repository follows the same security policy as the main Model Context Protocol project.

## SEP-1686: Tasks

res-1ee64c5f74d89842b8c1 · 1 file · extracted · source excerpt

seps/1686-tasks.md

This SEP improves support for task-based workflows in the Model Context Protocol (MCP). It introduces both the \*\*task primitive\*\* and the associated \*\*task ID\*\*, which can be used to query the state and results of a task, up to a server-defined duration after the task has completed. This primitive is designed to…

## SEP-2663: Tasks Extension

res-2e7f93ac86b464c6dac0 · 1 file · extracted · source excerpt

seps/2663-tasks-extension.md

This SEP defines an extension that allows a server to respond to a \`tools/call\` request with an asynchronous \_task handle\_ instead of a final result, allowing the client to retrieve the eventual result by polling. The extension introduces three methods: \`tasks/get\`, \`tasks/update\`, and \`tasks/cancel\`; a…

## Tasks

res-7b462953b4e74eac87b2 · 1 file · extracted · source excerpt

specification/2026-07-28/tasks.md

This extension allows a server to respond to a \`tools/call\` request with an asynchronous \_task handle\_ instead of a final result, allowing the client to retrieve the eventual result by polling. The extension introduces three methods: \`tasks/get\`, \`tasks/update\`, and \`tasks/cancel\`; a polymorphic-result…

## Tasks

res-9e74df9aec47bbe8a391 · 1 file · extracted · source excerpt

specification/draft/tasks.md

This extension allows a server to respond to a \`tools/call\` request with an asynchronous \_task handle\_ instead of a final result, allowing the client to retrieve the eventual result by polling. The extension introduces three methods: \`tasks/get\`, \`tasks/update\`, and \`tasks/cancel\`; a polymorphic-result…

## Tasks Extension Maintainers

res-39da3bd6270d44ea37b6 · 1 file · extracted · source excerpt

MAINTAINERS.md

This document lists the maintainers of the MCP Tasks extension.

## Troubleshooting

res-601363620a4bcd6ed024 · 1 file · extracted · source excerpt

typescript/troubleshooting.md

Create the Tasks session after the SDK client connects:

## TypeScript API

res-a44317259bc97791dd49 · 1 file · extracted · source excerpt

typescript/index.md

const execution = await session.callTool("generate\_report", { format: "pdf", }); const { outcome } = await execution.settle();

