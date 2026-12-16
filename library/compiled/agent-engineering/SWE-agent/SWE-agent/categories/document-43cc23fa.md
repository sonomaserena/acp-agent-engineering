# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Adding Custom Tools

res-ad0a5e5791d324b34f3f · 1 file · extracted · source excerpt

docs/usage/adding\_custom\_tools.md

Every SWE-agent tool is organized as a "bundle" - a directory containing:

## Batch mode

res-10d63eb98e257b0fec02 · 1 file · extracted · source excerpt

docs/usage/batch\_mode.md

So you've decided to run SWE-agent on a lot of issues in parallel. Great, the \`run-batch\` command is exactly here for that. Let's run on three \[SWE-bench\](https://www.swebench.com/) issues which will be downloaded automatically.

## Changing the demonstrations

res-39c17d5569ca052cceca · 1 file · extracted · source excerpt

docs/config/demonstrations.md

An important way to show LMs how to use commands and interact with the environment is through providing a demonstration - which is basically a completed \[trajectory\](../usage/trajectories.md) that the LM can learn from.

## Command line basics

res-6d53f871acf223cd3bd9 · 1 file · extracted · source excerpt

docs/usage/cl\_tutorial.md

Before we start with a more structured explanation of the command line options, here are a few examples that you might find immediately useful:

## Competitive runs

res-c48e33f652ca87740dfd · 1 file · extracted · source excerpt

docs/usage/competitive\_runs.md

Examples of configurations for SWE-bench submissions:

## Configuration

res-bcc8bf4beca3fddb4f9e · 1 file · extracted · source excerpt

docs/config/config.md

This page contains details describing how to write your own configurations to control how agents can interact with the \`SWEEnv\` environment.

## Configuring tools

res-af4cc2dc8a72335a0900 · 1 file · extracted · source excerpt

docs/config/tools.md

Tools are one one of the ways to configure and extend the agent.

## Environment variables

res-e69092ad44d0379e6b7d · 1 file · extracted · source excerpt

docs/config/env.md

This page details all environment variables that are currently in use by SWE-agent.

## Environments

res-18f540b2cafa9690bc40 · 1 file · extracted · source excerpt

docs/config/environments.md

SWE-agent runs on docker images (\`python:3.11\` by default). If you are running on SWE-Bench, every instance has a docker image that we pull from dockerhub.

## Hello world

res-b841e7c3453dd8e1986f · 1 file · extracted · source excerpt

docs/usage/hello\_world.md

After installing SWE-agent, you have the \`sweagent\` command available. Run \`sweagent --help\` to see the list of subcommands. The most important ones are

## Inspecting trajectories

res-65e0a4057481c8eec1db · 1 file · extracted · source excerpt

docs/usage/inspector.md

You should see a folder called \`trajectories\` in your working directory. Let's go to one of the \*experiment directories\*:

## leetcode\_example.md

res-4eff511637cd9fe89f40 · 1 file · extracted · source excerpt

docs/usage/leetcode\_example.md

Given an unsorted integer array nums. Return the smallest positive integer that is not present in nums.

## Models

res-45d63f825803095445fc · 1 file · extracted · source excerpt

docs/config/models.md

See \[the model section\](../installation/keys.md) in the installation guide. Remember to unset spending limits and configure the action parser if you cannot support function calling.

## Multimodal Support

res-e863837e816ea934abaa · 1 file · extracted · source excerpt

docs/usage/multimodal.md

SWE-agent supports multimodal AI models that can process both text and images. This enables the agent to work with visual context from GitHub issues, such as screenshots, diagrams, and UI mockups.

## Output files

res-41d4d570606dc21e67c6 · 1 file · extracted · source excerpt

docs/usage/trajectories.md

The \[\`trajectories/\`\](https://github.com/SWE-agent/SWE-agent/tree/main/trajectories) folder is the default location that experiment results (for example invocations of \[\`sweagent run\`\](cl\_tutorial.md)) will be written to.

## SWE-agent command line interface

res-663fe42f952ce882f90c · 1 file · extracted · source excerpt

docs/usage/cli.md

All functionality of SWE-agent is available via the command line interface via the \`sweagent\` command.

## templates.md

res-e67e46b107127fc14c0a · 1 file · extracted · source excerpt

docs/config/templates.md

The following diagram illustrates where each template is shown within a single episode of solving one task instance.

## User guides

res-15c410571e14efe10767 · 1 file · extracted · source excerpt

docs/usage/index.md

This part of the documentation covers more details about configuring and developing SWE-agent. Just want to run it? See \[getting started\](../index.md) instead!

## Using SWE-agent for coding challenges

res-356249844eb7af4e4802 · 1 file · extracted · source excerpt

docs/usage/coding\_challenges.md

Let's start with a new problem statement. For this, put the problem you want to solve in a markdown file \`problem.md\`, for example:

## What's next?

res-b5d6d57d0404fc31b6d4 · 1 file · extracted · source excerpt

docs/usage/whats\_next.md

Congratulations, this is currently the last tutorial!

