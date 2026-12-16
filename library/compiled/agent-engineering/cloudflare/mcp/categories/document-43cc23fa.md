# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## MCP Apps

res-4527c02c831a72a99931 · 1 file · extracted · source excerpt

docs/mcp-apps.md

An MCP App is a tool whose result an \[MCP Apps\](https://github.com/modelcontextprotocol/ext-apps) host (ChatGPT, Claude) renders with a static HTML resource. Clients without Apps read the same result as JSON text and \`structuredContent\`, so an App never hides information from the model.

## MCP Events for real-time issues

res-9a63f14371b172088b52 · 1 file · extracted · source excerpt

docs/mcp-events.md

The authenticated \`/mcp\` endpoint implements webhook delivery from the \[MCP Events extension\](https://github.com/modelcontextprotocol/ext-events/blob/main/specification/beta/events/events.mdx) (\`io.modelcontextprotocol/events\`): \`events/list\`, \`events/subscribe\` and \`events/unsubscribe\`. It declares the extension…

## Worker diagram App

res-e7407a1ccaaf62341b16 · 1 file · extracted · source excerpt

docs/worker-diagram.md

Given an exact Worker name (and optionally its account), the collector makes a bounded scan (at most 48 fixed GET reads, each retried up to 3 times on a short 429, and 45 seconds for the whole call, finding the account included) of the Worker's configured one-hop relationships: incoming and outgoing service…

