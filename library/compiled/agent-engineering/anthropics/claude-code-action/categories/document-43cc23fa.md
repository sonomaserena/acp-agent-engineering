# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Advanced Configuration

res-17ed18489a956f326ec0 · 1 file · extracted · source excerpt

docs/configuration.md

You can add custom MCP (Model Context Protocol) servers to extend Claude's capabilities using the \`--mcp-config\` flag in \`claude\_args\`. These servers merge with the built-in GitHub MCP servers.

## Capabilities and Limitations

res-363c38e222b6214cd9de · 1 file · extracted · source excerpt

docs/capabilities-and-limitations.md

The action doesn't give Claude tools for these. In \[auto mode\](./usage.md#permission-mode), the default, a tool call outside your allow rules can still run if the safety review passes it. For a strict list, use \`--permission-mode acceptEdits\`.

## Cloud Providers

res-7a0177596674a836c523 · 1 file · extracted · source excerpt

docs/cloud-providers.md

You can authenticate with Claude using any of these four methods:

## Custom Automations

res-d7f82babe4e17de6fefb · 1 file · extracted · source excerpt

docs/custom-automations.md

These examples show how to configure Claude to act automatically based on GitHub events. When you provide a \`prompt\` input, the action automatically runs in agent mode without requiring manual @mentions. Without a \`prompt\`, it runs in interactive mode, responding to @claude mentions.

## Experimental Features

res-d3c796caa8b45cf8dc1f · 1 file · extracted · source excerpt

docs/experimental.md

The action intelligently detects the appropriate execution mode based on your workflow context, eliminating the need for manual mode configuration.

## Frequently Asked Questions (FAQ)

res-57cdcc6b6701a7ce3b3a · 1 file · extracted · source excerpt

docs/faq.md

This FAQ addresses common questions and gotchas when using the Claude Code GitHub Action.

## Migration Guide: v0.x to v1.0

res-c27572d4a0b169a6124b · 1 file · extracted · source excerpt

docs/migration-guide.md

This guide helps you migrate from Claude Code Action v0.x to v1.0. The new version introduces intelligent mode detection and simplified configuration while maintaining backward compatibility for most use cases.

## Security

res-2c506cc756a5333f8fb5 · 1 file · extracted · source excerpt

docs/security.md

For \`workflow\_run\` events, the action checks the repository access of the actor that started the upstream run (for example, the author of the fork pull request that triggered your CI workflow) in addition to the workflow actor. When the run came from a fork, it also checks the fork's owner, because GitHub credits a…

## Setup Guide

res-4ca53116333428d7d34e · 1 file · extracted · source excerpt

docs/setup.md

1. Install the Claude GitHub app to your repository: https://github.com/apps/claude 2. Add authentication to your repository secrets (\[Learn how to use secrets in GitHub Actions\](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions)): - Either…

## Solutions &amp; Use Cases

res-30342f56b15297eebb79 · 1 file · extracted · source excerpt

docs/solutions.md

This guide provides complete, ready-to-use solutions for common automation scenarios with Claude Code Action. Each solution includes working examples, configuration details, and expected outcomes.

## Usage

res-72376d0b487d7231cf31 · 1 file · extracted · source excerpt

docs/usage.md

Add a workflow file to your repository (e.g., \`.github/workflows/claude.yml\`):

