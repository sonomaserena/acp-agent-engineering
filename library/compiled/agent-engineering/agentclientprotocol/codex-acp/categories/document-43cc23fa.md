# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Account quota

res-f0ac53f5a6636983592e · 1 file · extracted · source excerpt

docs/account-quota.md

The adapter advertises \`quota: {}\` in v1 \`agentCapabilities\` and v2 \`capabilities\`. After initialization a client can call \`quota/status\` with \`{}\`, even before opening a session. The response is a full snapshot of the account allowances Codex reports. For example, a plan with one five-hour window can return the…

## AIR extensions in codex-acp

res-42ebdbf9a033893f8c04 · 1 file · extracted · source excerpt

docs/air-extensions.md

This document is the wire contract of the JetBrains AIR extensions that \`codex-acp\` implements. It describes only this adapter.

## Async questions

res-bc4aed02960337d8d688 · 1 file · extracted · source excerpt

docs/async-questions.md

Codex's \`request\_user\_input\_async\` tool lets the agent ask the user questions without waiting for an answer. Unlike the blocking \`request\_user\_input\` of Plan mode, it is not an app-server request: Codex emits an \`agentMessage\` item with \`delivery: "async"\` and \`questions\`, tells the model that the questions were…

## Authentication

res-d668c4928a76a6aa5881 · 1 file · extracted · source excerpt

docs/authentication.md

The adapter advertises its login methods in the \`initialize\` response (\`authMethods\`). The client signs in with \`authenticate\` (v1) or \`auth/login\` (v2). Both take the same params and behave the same way. See the \[ACP v1 authentication guide\](https://agentclientprotocol.com/protocol/v1/authentication) and the \[ACP…

## Authentication status

res-431797aa977d79283b06 · 1 file · extracted · source excerpt

docs/auth-status.md

After \`initialize\`, check for \`auth.status: {}\` in the agent's capabilities (\`agentCapabilities\` in v1, \`capabilities\` in v2). Send \`auth/status\` with \`{}\` to check the agent's default configuration before opening a session. The query also works after a session is open. See the \[ACP v1 authentication…

## Background work

res-9b630b97d286ff3787f6 · 1 file · extracted · source excerpt

docs/background-work.md

On ACP v2, every live \`state\_update\` includes a \`background\` snapshot. An empty list means nothing is running independently. The adapter sends \`null\` while synchronizing a resume or when it cannot tell which terminals are detached. It sends the verified list when available. The final resume snapshot follows any…

## Client-set session titles

res-4d362e56fa0d0e64328a · 1 file · extracted · source excerpt

docs/session-title.md

The adapter supports the standard ACP \`session/set\_title\` method on v1 and v2. It advertises \`agentCapabilities.sessionCapabilities.title: {}\` on v1 and \`capabilities.session.title: {}\` on v2. No Client capability or AIR extension is required.

## Known models

res-afb2dcc9b65a1119becb · 1 file · extracted · source excerpt

docs/known-models.md

AIR offers the known models of each agent as the \`behavesAs\` choices of its model list. AIR asks the agent for these models with the extension request \`\_providers/models\`. The adapter answers from the running Codex app-server.

## MCP startup await timeout

res-313a20df369286326dcc · 1 file · extracted · source excerpt

docs/mcp-startup-await-timeout.md

There is no built-in default timeout: an omitted field means do not wait

## MCP-over-ACP

res-97891f588e9608fbb739 · 1 file · extracted · source excerpt

docs/mcp-over-acp.md

A client can serve MCP tools over its existing ACP connection. Check \`agentCapabilities.mcpCapabilities.acp: true\` on ACP v1 or \`capabilities.session.mcp.acp: {}\` on v2. Register the server on that connection \*\*before\*\* sending a session setup request: Codex can discover tools before the request returns.

## Model list of a \`providers/set\` gateway

res-4183a4a48ef1682f5fda · 1 file · extracted · source excerpt

docs/model-list.md

AIR keeps one model list for each API key source. With a model list, the adapter offers the models of the list in the model picker, and runs each one with the settings of a Codex model. Without one, the adapter narrows the Codex models to the listed ones, as \[Models of a \`providers/set\`…

## Native subagent sessions

res-93a6510fc99e472c13bf · 1 file · extracted · source excerpt

docs/subagent-sessions.md

ACP v2 always uses the standard contract, including for Air clients.

## Permission profiles

res-7949636f10d565d6c221 · 1 file · extracted · source excerpt

docs/permission-profiles.md

Codex permission profiles appear alongside the adapter's existing modes. Session setup reads every page of \`permissionProfile/list\` for the session's \`cwd\`. Only allowed, user-defined profiles are offered; built-in IDs starting with \`:\` and disallowed profiles are omitted.

## Plans

res-2c5042a13b5ed6cc466d · 1 file · extracted · source excerpt

docs/plans.md

The adapter follows the \[ACP plan operations\](https://agentclientprotocol.com/protocol/v1/agent-plan). On v1, a client opts in to \`plan\_update\` with \`clientCapabilities.plan: {}\`. On v2, every client gets \`plan\_update\`, and no capability is needed.

## Read-only session history

res-e883addbe61abe2b5016 · 1 file · extracted · source excerpt

docs/session-read.md

Clients can use \`\_session/read\` to preview a session that is currently open in another Codex client (such as the Codex desktop app, CLI, or another IDE), where \`session/load\` and \`session/resume\` fail with \`thread\_active\_writer\`, or to inspect stored/archived sessions without taking ownership.

## Releases

res-94fd84d8893cd91cd0c7 · 1 file · extracted · source excerpt

docs/RELEASES.md

Releases are automated by \[release-please\](https://github.com/googleapis/release-please) in \[\`.github/workflows/publish.yml\`\](../.github/workflows/publish.yml). Every push to \`main\` re-computes the next version from the conventional commit messages and keeps a single release PR open, titled \`chore(main): release…

## Session compaction

res-2df107e65311ada5ac97 · 1 file · extracted · source excerpt

docs/session-compaction.md

The adapter reports \[session compaction\](https://agentclientprotocol.com/protocol/v2/prompt-lifecycle#session-compaction) to every v2 client. V1 clients opt in during initialization:

## Session cursors

res-d9b67bd72fb4d95979fc · 1 file · extracted · source excerpt

docs/session-cursors.md

A session cursor is a position of a session that a method can act at, as the unstable ACP session cursors RFD defines. The adapter announces them with \`cursor\_update\` and accepts them in \`session/fork\`, in \[\`session/rewind\`\](session-rewind.md) and, for AIR, in \[\`\_session/rewind\`\](air-extensions.md#session-rewind).

## Session model provider

res-226877715ae0daa3bd02 · 1 file · extracted · source excerpt

docs/session-model-provider.md

A Codex chat stays on the model provider it was created with. Codex does not move a saved thread to another provider, and it needs that provider configured to continue the thread.

## Session options

res-064fd7c9c90112dd163f · 1 file · extracted · source excerpt

docs/session-options.md

Use \`session/options\` to populate a settings picker before opening a session. Check the capability in the initialize response before calling the method or sending initial values. The adapter omits the capability for JetBrains 2026.1 clients, which have session config options disabled.

## Session rewind

res-d4e4b6de48251cb21824 · 1 file · extracted · source excerpt

docs/session-rewind.md

AIR clients can still call the older \[\`\_session/rewind\`\](air-extensions.md#session-rewind) extension, which refuses where this method stops work.

## Session steering

res-7368d526f239438873fb · 1 file · extracted · source excerpt

docs/steering.md

Steering delivers a message into a running Codex turn, so a client can adjust the agent mid-task instead of queueing until the turn ends or cancelling it. The method is \`\_session/steering\`, a pre-standard ACP extension also shipped by claude-agent-acp; the standardization proposal is \[agent-client-protocol PR…

## Skills of additional directories

res-a07a677d9a6e96835e4f · 1 file · extracted · source excerpt

docs/additional-directory-skills.md

A session can use the skills stored in its additional directories. Each session gets only the skills of its own directories, even when several sessions run in one codex-acp process. ACP v1 and v2 behave the same.

