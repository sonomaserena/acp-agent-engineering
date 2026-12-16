# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## AI Gateway service

res-df00e2eebc9dcc47561a · 1 file · extracted · source excerpt

ai-gateway/README.md

A standalone Rust gateway for native provider APIs under two namespaces:

## Instrumentation at Langfuse

res-9e07717aad63903c4847 · 1 file · extracted · source excerpt

packages/shared/src/server/instrumentation/README.md

Throughout our applications we want to use as much Otel as possible. This helps us to be flexible choosing our observability backend, and we will benefit from features and packages built by the Otel community.

## Normalized I/O parser

res-d24889738c1fd1fac340 · 1 file · extracted · source excerpt

packages/shared/src/utils/normalized-io/README.md

One parser owns observation I/O interpretation. \`normalizeIO(source)\` turns raw observation input/output/metadata into a canonical, provider-independent representation; downstream consumers (ClickHouse tool columns, eval records, rendering) derive their shapes from that representation.

## README.md

res-b335630551682c19a781 · 2 files · extracted · source excerpt

README.md

Langfuse is an \*\*open source AI engineering platform\*\* for \*\*agent evals and observability\*\*. It is one open platform for every AI call your company makes and every agent your teams build: track usage and costs, \*\*trace and evaluate\*\* agents, and use production data to ship better AI. Use Langfuse Cloud or…

## Score Interfaces

res-59c20d4543e9cf6f32f6 · 1 file · extracted · source excerpt

packages/shared/src/features/scores/interfaces/README.md

This directory contains all type definitions, schemas, and validation logic for Langfuse scores.

## Trace transcript storage

res-4ec639c97192821ff0e4 · 1 file · extracted · source excerpt

packages/shared/src/server/eventsDispatch/README.md

Live schema changes do not change V1. When the adapters stop compiling or the fixture round trip fails, decide: a compatible optional field may be added to V1 if absent values are safe for old readers; anything else starts \`versions/v2.ts\` with its own adapters and a read dispatch on the envelope's \`schemaVersion\`.…

## Transcript

res-0f9d4f455ca95eac2608 · 1 file · extracted · source excerpt

packages/shared/src/server/transcript/README.md

Builds a conversation transcript from the observations of one trace.

