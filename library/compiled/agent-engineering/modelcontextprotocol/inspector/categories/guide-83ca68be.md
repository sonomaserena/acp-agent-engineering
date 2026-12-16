# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Inspector V2 Brief

res-38ba88a56addaab91f66 · 1 file · extracted · source excerpt

specification/README.md

The existing Inspector is hard to maintain for a number of reasons. We decided to create a more maintainable Inspector from the ground up, that retains the deterministic boundary of operation, but exposes a plugin architecture.

## MCP Inspector

res-b335630551682c19a781 · 2 files · extracted · source excerpt

README.md

A developer tool for inspecting \[Model Context Protocol\](https://modelcontextprotocol.io) (MCP) servers. It ships as a single package, \`@modelcontextprotocol/inspector\`, that provides four ways to inspect a server:

## MCP Inspector CLI Client

res-1741b6a18f7df5d49301 · 1 file · extracted · source excerpt

clients/cli/README.md

CLI for the Inspector: connect, run a \`--method\`, disconnect. Invoked as \`mcp-inspector --cli\`.

## MCP Inspector TUI Client

res-feb3fa2b4f429b0203ba · 1 file · extracted · source excerpt

clients/tui/README.md

The Terminal User Interface (TUI) client brings the interactive exploration capabilities of the Web Client directly to your terminal. It is built using \[Ink\](https://github.com/vadimdemedes/ink) to provide a rich, React-like component experience in a command-line environment.

## MCP Inspector Web Client

res-b5eed40c1aeadf0c6ed4 · 1 file · extracted · source excerpt

clients/web/README.md

The browser incarnation of the Inspector: a \*\*Vite + React + \[Mantine\](https://mantine.dev)\*\* single-page app backed by a small \*\*Node (Hono)\*\* server. The SPA is presentational — it renders data and fires callbacks; all MCP state comes from the shared \`@inspector/core\` hooks. The backend proxies MCP connections,…

