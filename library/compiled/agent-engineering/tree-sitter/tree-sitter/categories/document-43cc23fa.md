# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## ABI versions

res-8d2f1b9f7086921159a6 · 1 file · extracted · source excerpt

docs/src/using-parsers/7-abi-versions.md

Parsers generated with tree-sitter have an associated ABI version, which establishes hard compatibility boundaries between the generated parser and the tree-sitter library.

## Advanced Parsing

res-700149ddcde627bd5c31 · 1 file · extracted · source excerpt

docs/src/using-parsers/3-advanced-parsing.md

In applications like text editors, you often need to re-parse a file after its source code has changed. Tree-sitter is designed to support this use case efficiently. There are two steps required. First, you must \_edit\_ the syntax tree, which adjusts the ranges of its nodes so that they stay in sync with the code.

## Basic Parsing

res-ebebff500fd5ddd5b9d5 · 1 file · extracted · source excerpt

docs/src/using-parsers/2-basic-parsing.md

In the example on the previous page, we parsed source code stored in a simple string using the \`ts\_parser\_parse\_string\` function:

## Getting Started

res-c4e86fad2e98e7e04edc · 1 file · extracted · source excerpt

docs/src/using-parsers/1-getting-started.md

To build the library on a POSIX system, just run \`make\` in the Tree-sitter directory. This will create a static library called \`libtree-sitter.a\` as well as dynamic libraries.

## Static Node Types

res-1dfb9c99e09d33263896 · 1 file · extracted · source excerpt

docs/src/using-parsers/6-static-node-types.md

In languages with static typing, it can be helpful for syntax trees to provide specific type information about individual syntax nodes. Tree-sitter makes this information available via a generated file called \`node-types.json\`. This \_node types\_ file provides structured data about every possible syntax node in a…

## Using Parsers

res-2cc1b97f4bfbf0f72195 · 1 file · extracted · source excerpt

docs/src/using-parsers/index.md

This guide covers the fundamental concepts of using Tree-sitter, which is applicable across all programming languages. Although we'll explore some C-specific details that are valuable for direct C API usage or creating new language bindings, the core concepts remain the same.

## Walking Trees with Tree Cursors

res-e800858bb5e7c1f45fd4 · 1 file · extracted · source excerpt

docs/src/using-parsers/4-walking-trees.md

You can access every node in a syntax tree using the \`TSNode\` APIs \[described earlier\]\[retrieving nodes\], but if you need to access a large number of nodes, the fastest way to do so is with a \_tree cursor\_. A cursor is a stateful object that allows you to walk a syntax tree with maximum efficiency.

