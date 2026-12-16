# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## \`effect\` package

res-f596eb5d6a74b3798ee1 · 1 file · extracted · source excerpt

docs/architecture/effect-package.md

Unblocking the caller immediately after processing the worker's Update result in \`RespondWorkflowTaskCompleted\` would introduce a poor design by tightly coupling these two separate concerns.

## Background

res-1456c0e5ba0f79c144dd · 1 file · extracted · source excerpt

docs/architecture/nexus.md

Nexus RPC is an open-source service framework for arbitrary-length operations whose lifetime may extend beyond a traditional RPC. It is an underpinning connecting durable executions within and across namespaces, clusters and regions – with an API contract designed with multi-team collaboration in mind. A service…

## CHASM: Coordinated Heterogeneous Application State Machines

res-f1f628bd794c432b4aa5 · 1 file · extracted · source excerpt

docs/architecture/chasm.md

This document is a step-by-step introduction to the core architecture and domain entities of the CHASM framework.

## History Service

res-9df9af443d6ac8b4ff9e · 1 file · extracted · source excerpt

docs/architecture/history-service.md

This page is an introduction to the History Service architecture and internal implementation. See \[Temporal overview\](./README.md) for a system architecture overview placing this in context.

## In-memory Timer Queue

res-298bdbcff3b75022f54e · 1 file · extracted · source excerpt

docs/architecture/in-memory-queue.md

This queue is similar to the normal persisted timer queue, but it exists only in memory, i.e. it never gets persisted. It is created by a generic \`MemoryScheduledQueueFactory\`, but currently serves only \[speculative Workflow Task\](./speculative-workflow-task.md) timeouts. Therefore, the only queue this factory…

## Matching Service

res-4bb11bfaa860e9ecb24b · 1 file · extracted · source excerpt

docs/architecture/matching-service.md

When throughput of tasks is low or polling by workers is rare, a polling worker can be "forwarded" from an empty partition to its parent partition. This is also true for a task on a partition which is not being polled, the task can be "forwarded" to a parent partition, hoping to find a poller. For small numbers of…

## Message Protocol

res-8487590608e3c6436293 · 1 file · extracted · source excerpt

docs/architecture/message-protocol.md

Unfortunately, this protocol didn't work for Workflow Update. The server cannot use events to ship Update request to the worker because in case the Update is rejected, it must completely disappear. But because the history is immutable, the server cannot delete any events from it. The initial implementation was…

## Outbound Queue Circuit Breaker

res-1f873e8e0fd87a06fbfd · 1 file · extracted · source excerpt

docs/architecture/circuit-breaker.md

Most work in Temporal's history service drives workflows forward internally. But some tasks make \*outbound\* calls to systems outside the server. The main example is \[Nexus\](./nexus.md): invoking a Nexus operation makes the server issue an HTTP request to a Nexus endpoint (which may be another Temporal namespace or…

## Retry

res-30366cc2df88df6e9745 · 1 file · extracted · source excerpt

docs/architecture/retry.md

The \`go.temporal.io/server/common/backoff\` package contains the retry primitives used across Temporal.

## schedules.md

res-accb488e2d32aaeb490d · 1 file · extracted · source excerpt

docs/architecture/schedules.md

This page documents the internal architecture behind Temporal's \[Schedules feature\](https://docs.temporal.io/schedule). The target audience are server developers who are maintaining or operating the Scheduler implementation. Readers should already have an understanding of the feature's functional capabilities and…

## Speculative Workflow Task

res-20bd2b24629f9e6a2074 · 1 file · extracted · source excerpt

docs/architecture/speculative-workflow-task.md

Every Workflow Task ships history events to the worker. It must always contain the two events \`WorkflowTaskScheduled\` and \`WorkflowTaskStarted\` (must be last!). There might be some events in-between them if they came in after the Workflow Task was scheduled but not yet started (e.g. when the Workflow worker was…

## Worker Commands

res-53cff01af57538b28852 · 1 file · extracted · source excerpt

docs/architecture/worker-commands.md

Worker commands are server-initiated commands sent to workers via Nexus. Each worker process has a dedicated task queue that it polls via Nexus RPC. This dedicated queue serves one or more workers running within the same process. This enables the server to push commands to workers without relying on activity…

## Workflow lifecycle

res-10b472ecbb89842a1f0e · 1 file · extracted · source excerpt

docs/architecture/workflow-lifecycle.md

Below we follow a typical sequence of events in the execution of the following very simple workflow pseudocode:

## Workflow Update

res-9288c3e020565b4bacf5 · 1 file · extracted · source excerpt

docs/architecture/workflow-update.md

Both have limitations. A Signal cannot be rejected and always records at least one event in the Workflow history. Also, there is no way for an API caller to know if a Signal was successfully processed by the Workflow - it is a fire-and-forget mechanism. Conversely, a Query cannot modify the Workflow state, i.e., it…

