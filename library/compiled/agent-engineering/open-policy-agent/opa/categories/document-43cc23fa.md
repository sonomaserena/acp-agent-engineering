# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Agent Tool Calling

res-8da888bc8d023d27fa47 · 1 file · extracted · source excerpt

docs/docs/agent-tool-calling.mdx

LLM models can call tools, which is sometimes called tool use. The LLM does not run a tool itself, but returns a structured request that names the tool and its parameters, and the program around the LLM, often called the harness or AI agent, runs the tool. For example, an LLM that needs to get the latest OPA…

## CLI Reference

res-6d6c29e11efae8ae3564 · 1 file · extracted · source excerpt

docs/docs/cli.md

The commands exposed in the \`opa\` executable are listed here in alphabetical order.

## Decision Logs

res-6f129401c99a20bb0980 · 1 file · extracted · source excerpt

docs/docs/management-decision-logs.md

OPA can periodically report decision logs to remote HTTP servers, using custom plugins, or to the console output; or any combination thereof. The decision logs contain events that describe policy queries. Each event includes the policy that was queried, the input to the query, bundle metadata, and other information…

## Integrating OPA

res-335b1042af1db9f08ca5 · 1 file · extracted · source excerpt

docs/docs/integration.md

OPA exposes domain-agnostic APIs that your service can call to manage and enforce policies. Read this page if you want to integrate an application, service, or tool with OPA.

## Policy Language

res-012e0ff834cae3786364 · 1 file · extracted · source excerpt

docs/docs/policy-language.md

OPA is purpose built for policy evaluation and uses its declarative language Rego to reason about structured data like API requests, infrastructure-as-code files, and configuration data. Rego lets you express desired rules and decisions as code, and is designed to be easy to read and write while being optimized for…

## Security

res-6a30746e2f7803f74498 · 1 file · extracted · source excerpt

docs/docs/security.md

This document provides guidelines for deploying OPA inside untrusted environments. You should read this document if you are deploying OPA as a service.

## Using OPA in CI/CD Pipelines

res-1c1df2df1913d5402a75 · 1 file · extracted · source excerpt

docs/docs/cicd/index.md

OPA supports implementing policy-as-code guardrails in &lt;abbr title="continuous integration/continuous deployment"&gt;CI/CD&lt;/abbr&gt; pipelines. With OPA, you can automatically verify configurations, validate outputs, and enforce organizational policies before code reaches production. OPA can implement custom checks…

