# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## \`getCurrentAgent()\`

res-1e677aed07c594b709b2 · 1 file · extracted · source excerpt

docs/agents/get-current-agent.md

The framework detects and wraps custom Agent methods during initialization so \`getCurrentAgent()\` can resolve the active agent inside them and the functions they call.

## Adding Agents to an Existing Project

res-0e48c5667afb0441dd0d · 1 file · extracted · source excerpt

docs/agents/adding-to-existing-project.md

This guide shows how to add agents to an existing Cloudflare Workers project. If you're starting fresh, see \[Getting Started\](./getting-started.md) instead.

## Agent Tools

res-af0ac17f048f2f008c54 · 1 file · extracted · source excerpt

docs/agents/agent-tools.md

Agent tools let one chat agent dispatch another chat-capable sub-agent as part of its work — per-run, parent-supervised delegation is the flagship use case for facet-backed dynamic agents. The child is a real sub-agent with its own Durable Object storage, messages, tools, resumable stream, and drill-in URL. The…

## Agents Documentation

res-769038fe43eef76817f5 · 1 file · extracted · source excerpt

docs/agents/index.md

Build stateful AI agents on Cloudflare Workers. An agent is a Durable Object: an addressable actor with its own SQLite database, alarms, and WebSockets. You can run one durable agent per user, account, task, or conversation, and pay close to nothing while it is idle.

## Browse the Web

res-3d94f7d637d60c7673d7 · 1 file · extracted · source excerpt

docs/agents/browse-the-web.md

Browser tools give your agents the full Chrome DevTools Protocol (CDP). Instead of a fixed set of actions (click, screenshot, navigate), the model writes code that sends CDP commands to a live browser, so it can use every domain, command, and event in the protocol.

## Callable Methods

res-bfd516b15bc283108424 · 1 file · extracted · source excerpt

docs/agents/callable-methods.md

Callable methods let clients invoke agent methods over WebSocket using RPC (Remote Procedure Call). Mark methods with \`@callable()\` to expose them to external clients like browsers, mobile apps, or other services.

## Chat Agents

res-a9eb3af242252bb52a37 · 1 file · extracted · source excerpt

docs/agents/chat-agents.md

Build AI-powered chat interfaces with \`AIChatAgent\` and \`useAgentChat\`. Messages are automatically persisted to SQLite, streams resume on disconnect, and tool calls work across server and client.

## Chat SDK state

res-33489e0520c8048e3d8d · 1 file · extracted · source excerpt

docs/agents/chat-sdk.md

Use \`agents/chat-sdk\` when you run the \[Chat SDK\](https://chat-sdk.dev/) inside an Agent and want the Chat SDK \`StateAdapter\` to use Agents sub-agents for durable state.

## Client SDK

res-f5f3527b0fc45d7464c0 · 1 file · extracted · source excerpt

docs/agents/client-sdk.md

Connect to agents from any JavaScript runtime — browsers, Node.js, Deno, Bun, or edge functions — using WebSockets or HTTP. The SDK provides real-time state synchronization, RPC method calls, and streaming responses.

## Client-Side Tools and Auto-Continuation

res-e4941aa87deda4ddce67 · 1 file · extracted · source excerpt

docs/agents/client-tools-continuation.md

Tools in \`AIChatAgent\` can be divided into two categories:

## Codemode (Experimental)

res-c4ba9d80540465feae38 · 1 file · extracted · source excerpt

docs/agents/codemode.md

Codemode lets LLMs write and execute code that orchestrates your tools, instead of calling them one at a time. Inspired by \[CodeAct\](https://machinelearning.apple.com/research/codeact), it works because LLMs are better at writing code than making individual tool calls — they have seen millions of lines of…

## Configuration

res-eff717a007d8bd614046 · 1 file · extracted · source excerpt

docs/agents/configuration.md

This guide covers everything you need to configure agents for local development and production deployment, including wrangler.jsonc setup, type generation, environment variables, and the Cloudflare dashboard.

## Connecting to MCP Servers

res-59fef8139f756d292076 · 1 file · extracted · source excerpt

docs/agents/mcp-client.md

Connect your agent to external MCP (Model Context Protocol) servers to use their tools, resources, and prompts. This enables your agent to interact with GitHub, Slack, databases, and other services through a standardized protocol.

## Creating MCP Servers

res-c79e344ca8f740649ef1 · 1 file · extracted · source excerpt

docs/agents/mcp-servers.md

Build an MCP server on Workers with \`createMcpHandler\` from \`agents/mcp/server\` and an MCP SDK v2 \`McpServer\`. The handler is stateless: every request gets a fresh server from your factory, so there is no Durable Object, session, or WebSocket to manage. It serves draft MCP \`2026-07-28\` and stateless 2025-era…

## Cross-Domain Authentication

res-12ce38d6833148b961bc · 1 file · extracted · source excerpt

docs/agents/cross-domain-authentication.md

When your Agents are deployed, to keep things secure, send a token from the client, then verify it on the server. This mirrors the shape used in PartyKit’s auth guide.

## Demystifying the Agent class

res-48e17d81e1ff9f54ec2d · 1 file · extracted · source excerpt

docs/agents/agent-class.md

The core of the \`agents\` library is the exported \`Agent\` class. Following the pattern from \[Durable Objects\](https://developers.cloudflare.com/durable-objects/api/), the main API for developers is to extend the \`Agent\` so those classes inherit all the built-in features. While this effectively is a supercharged…

## Durable Execution

res-c3b04999aed0d267f486 · 1 file · extracted · source excerpt

docs/agents/durable-execution.md

Run work that survives Durable Object eviction. \`runFiber()\` registers a task in SQLite, keeps the agent alive during execution, lets you checkpoint intermediate state with \`stash()\`, and calls \`onFiberRecovered()\` on the next activation if the agent was evicted mid-task.

## Durable Object lifecycle

res-7203799b4806b917841d · 1 file · extracted · source excerpt

docs/agents/lifecycle.md

export class MyObject extends DurableObject&lt;Env&gt; { readonly lifecycle = Lifecycle.install(this);

## Dynamic agents (facets)

res-7aab170fd5dd03b9dbbd · 1 file · extracted · source excerpt

docs/agents/sub-agents.md

Dynamic agents are child Durable Objects \*\*colocated under and supervised by\*\* a parent agent, built on the runtime's facet primitive. Each child runs in its \*\*own isolate\*\* with its \*\*own SQLite database\*\*, but lives inside the parent's Durable Object: the parent spawns it, can abort or delete it, and is the only…

## Email Service

res-d7eda9e5d906916b0e9e · 1 file · extracted · source excerpt

docs/agents/email.md

Agents can send and receive email with Cloudflare's \[Email Service\](https://developers.cloudflare.com/email-service/). This guide shows how to send outbound email with the Workers binding, route inbound mail into Agents, and handle follow-up replies securely.

## Fetch the Web (Beta)

res-968b7cde4001dd0022c6 · 1 file · extracted · source excerpt

docs/agents/fetch-the-web.md

The host decides which URLs can be fetched, how much is read, and how long a fetch may take. The model only chooses the URL, where to continue reading, and whether to get the body converted or raw.

## Getting Started

res-3399cdbe95c7ea966b79 · 1 file · extracted · source excerpt

docs/agents/getting-started.md

Build AI agents that persist, think, and act. Agents run on Cloudflare's global network, maintain state across requests, and connect to clients in real-time via WebSockets.

## HTTP &amp; WebSockets

res-0475f2026a666bc50d4d · 1 file · extracted · source excerpt

docs/agents/http-websockets.md

Agents handle both HTTP requests and WebSocket connections, giving you flexibility to build REST APIs, real-time applications, or hybrid architectures.

## Human in the Loop

res-03dfebfb4b6a166f59a1 · 1 file · extracted · source excerpt

docs/agents/human-in-the-loop.md

Human-in-the-loop (HITL) patterns allow agents to pause execution and wait for human approval, confirmation, or input before proceeding. This is essential for compliance, safety, and oversight in agentic systems.

## Long-Running Agents

res-5f163a2c6a13ead9dc17 · 1 file · extracted · source excerpt

docs/agents/long-running-agents.md

Build agents that persist for days, weeks, or months — surviving restarts, waking on demand, and managing work that spans far longer than any single request.

## MCP Transports

res-31b43cedb0d70ed71bb5 · 1 file · extracted · source excerpt

docs/agents/mcp-transports.md

This page covers the transport your MCP server uses and the transports an Agent can use to connect to other MCP servers.

## Migrate AI SDK v6 and v7 tracing to OTLP

res-54735e68928db9eb846a · 1 file · extracted · source excerpt

docs/agents/migration-to-otlp-tracing-ai-sdk.md

If you already use \`wrapAISDK(ai)\`, pass a tracing configuration with an explicit exporter. Without it, the wrapper continues to write Workers custom spans, which do not reach the agent traces view.

## Migrate AIChatAgent tracing to OTLP

res-80fa5560942adcf3dc88 · 1 file · extracted · source excerpt

docs/agents/migration-to-otlp-tracing-ai-chat.md

If you previously relied on Workers tracing, set an explicit exporter on the agent for the turn span. To include model and tool spans, also pass the same configuration object to \`wrapAISDK\` inside the agent. Move a module-level wrapper into the agent so it can use the agent's configuration.

## Migrate Think tracing to OTLP

res-0576c216c12b4e88aa70 · 1 file · extracted · source excerpt

docs/agents/migration-to-otlp-tracing-think.md

If your Think agent relied on Workers tracing alone, add an explicit exporter to send GenAI spans to the agent traces view. The SDK does not discover a binding. Here the Worker has an OTLP binding named \`OTLP\`.

## Migrating AI SDK tracing to the OTLP binding

res-2d89821389f83ae86a82 · 1 file · extracted · source excerpt

docs/agents/migration-to-otlp-tracing.md

New to tracing? \[Trace your first agent turn\](./getting-started-with-tracing.md) walks through setup from the Worker binding to the dashboard.

## Migrating from AI SDK v4 to v5

res-d0e2355a439efbf7b748 · 1 file · extracted · source excerpt

docs/agents/migration-to-ai-sdk-v5.md

This guide covers the changes needed when upgrading from AI SDK v4 to v5 with \`@cloudflare/ai-chat\`.

## Migrating from AI SDK v5 to v6

res-683d33213389e8ebd49a · 1 file · extracted · source excerpt

docs/agents/migration-to-ai-sdk-v6.md

This guide covers the changes needed when upgrading from AI SDK v5 to v6 with \`@cloudflare/ai-chat\`.

## Models

res-424e44b6966e9aa17098 · 1 file · extracted · source excerpt

docs/agents/models.md

A string needs no vendor package and no vendor key: AI Gateway's catalog names the model, picks the provider, converts the request, and bills through Unified Billing or a key stored on the gateway. A model object keeps the vendor's own request and parser, so every vendor feature its package supports works.

## Models for pi-ai

res-233bcf95b1bf1ab2fa4c · 1 file · extracted · source excerpt

docs/agents/models-pi-ai.md

const ai = createAI({ binding: env.AI, id: "prod", cacheTtl: 60 });

## Observability

res-e7042c8b8fc51a57c766 · 1 file · extracted · source excerpt

docs/agents/observability.md

Agents emit structured events for every significant operation — RPC calls, state changes, schedule execution, workflow transitions, MCP connections, and more. These events are published to \[diagnostics channels\](https://developers.cloudflare.com/workers/runtime-apis/nodejs/diagnostics-channel/) and are silent by…

## Push Notifications

res-039b176890c24b83f4de · 1 file · extracted · source excerpt

docs/agents/push-notifications.md

Send browser push notifications from your agent — even when the user has closed the tab. By combining the agent's persistent state (for storing push subscriptions), scheduling (for timed delivery), and the \[Web Push API\](https://developer.mozilla.org/en-US/docs/Web/API/Push\_API), you can reach users who are…

## Queue

res-491f08b6cbf830e352cb · 1 file · extracted · source excerpt

docs/agents/queue.md

Durable background work for an Agent or any Lifecycle Object. A queued item persists a callback name and a payload, runs from the Durable Object's alarm loop one item at a time in push order, retries when the callback throws, and survives the object leaving memory.

## Readonly Connections

res-64cbb0fbff996f440269 · 1 file · extracted · source excerpt

docs/agents/readonly-connections.md

Readonly connections restrict certain WebSocket clients from modifying agent state while still letting them receive state updates and call non-mutating RPC methods.

## Resumable Streaming

res-2e4a3272a0ab672ff0d8 · 1 file · extracted · source excerpt

docs/agents/resumable-streaming.md

The \`AIChatAgent\` class provides \*\*automatic resumable streaming\*\* out of the box. When a client disconnects and reconnects during an active stream, the response automatically resumes from where it left off.

## Retries

res-f23818f0c3c5d04fb3e4 · 1 file · extracted · source excerpt

docs/agents/retries.md

Retry failed operations with exponential backoff and jitter. The Agents SDK provides built-in retry support for scheduled tasks, queued tasks, and a general-purpose \`this.retry()\` method for your own code.

## Review PiHarness and pi-durable tracing defaults

res-986f4011461ae0514e04 · 1 file · extracted · source excerpt

docs/agents/migration-to-otlp-tracing-pi.md

For a harness you open yourself, use \`piTracing({ exporter: env.OTLP, content: false })\`. To exclude only error text from the default recording, use \`errors: false\` instead of \`content: false\`.

## Routing

res-4cd4ca3be71677b9aa27 · 1 file · extracted · source excerpt

docs/agents/routing.md

This guide explains how requests are routed to agents, how naming works, and patterns for organizing your agents.

## Scheduling

res-6c1742608594db124ae1 · 1 file · extracted · source excerpt

docs/agents/scheduling.md

Schedule tasks to run in the future — whether that's seconds from now, at a specific date/time, or on a recurring cron schedule. Scheduled tasks survive agent restarts and are persisted to SQLite.

## Search the Web (Beta)

res-fdcb1ab367fb0857e2c3 · 1 file · extracted · source excerpt

docs/agents/search-the-web.md

This page covers what the SDK adds on top of the API. For the binding, the providers, pricing, payment, and the error codes, see the \[Web Search API docs\](https://developers.cloudflare.com/web-search/).

## Securing MCP Servers

res-051ea2129d9033b80938 · 1 file · extracted · source excerpt

docs/agents/securing-mcp-servers.md

MCP servers, like any web application, need to be secured so they can be used by trusted users without abuse. The MCP specification uses OAuth 2.1 for authorization between MCP clients and servers.

## Sessions

res-5bdd682b50f9c61671ed · 1 file · extracted · source excerpt

docs/agents/sessions.md

Think's \[context\](https://github.com/cloudflare/agents/blob/main/docs/think/context.md) arranges the system prompt beside a session; it never changes a message.

## State Management

res-68004d71ccbedccd718d · 1 file · extracted · source excerpt

docs/agents/state.md

Agents provide built-in state management with automatic persistence and real-time synchronization across all connected clients.

## Streams

res-4aef5861dd5a328ba164 · 1 file · extracted · source excerpt

docs/agents/streams.md

export class ReportObject extends DurableObject&lt;Env&gt; { readonly streams = new Streams(); readonly lifecycle = Lifecycle.install(this).use(this.streams); } \`\`\`

## Tasks

res-932bfa3002ac063bcea4 · 1 file · extracted · source excerpt

docs/agents/tasks.md

The capability never touches the Durable Object's physical alarm. Every non-terminal run's deadline is mirrored as one job in the Lifecycle work queue (a retime is a same-id replace), and Lifecycle derives the single physical alarm from queue state — so Tasks, the \[Scheduler\](./scheduling.md), and other…

## Third-Party Licenses

res-7c5dc06e19ff89ead6e5 · 1 file · extracted · source excerpt

THIRD\_PARTY\_LICENSES.md

This project incorporates code from the following open-source projects.

## Trace your first agent turn

res-ee61271b390c9c236ec6 · 1 file · extracted · source excerpt

docs/agents/getting-started-with-tracing.md

Start with a Worker that already answers a message. You will send one turn to the Cloudflare dashboard and check which model and tools ran. If you need an agent first, \[build a Think agent\](https://github.com/cloudflare/agents/blob/main/docs/think/getting-started.md) with \`@cloudflare/think\`.

## Trigger patterns

res-1203fc601187fbec41e2 · 1 file · extracted · source excerpt

docs/agents/server-driven-messages.md

Send messages and trigger LLM responses from the server without a human action. Use this for scheduled follow-ups, queue processing, email-triggered responses, and autonomous agent workflows.

## Voice Agents

res-daa4f0235def3e908a2c · 1 file · extracted · source excerpt

docs/agents/voice.md

Build real-time voice agents with speech-to-text, text-to-speech, and conversation persistence. Audio streams over WebSocket — no SFU or meeting infrastructure required.

## Webhooks

res-6717bdf418dfe1eb5e0f · 1 file · extracted · source excerpt

docs/agents/webhooks.md

Receive webhook events from external services and route them to dedicated agent instances. Each webhook source (repository, customer, device) can have its own agent with isolated state, persistent storage, and real-time client connections.

## Workflows Integration

res-61e84765cc436184e24e · 1 file · extracted · source excerpt

docs/agents/workflows.md

Integrate \[Cloudflare Workflows\](https://developers.cloudflare.com/workflows/) with Agents for durable, multi-step background processing while Agents handle real-time communication.

