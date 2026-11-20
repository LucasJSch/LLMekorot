# Project: Jewish Text Source-Based Chat

Build a web application for asking questions about Jewish texts and receiving answers based **only on the contents of the indexed sources**.

## Goal

The purpose of the application is to answer:

> "What do these sources say about this topic?"

It should **not** attempt to determine the final halachic ruling, reconcile different opinions, or provide independent reasoning.

The LLM should primarily retrieve relevant passages and explain/summarize what those passages say.

## Sources

The initial corpus consists of (v0.1):

* Mishnah
* Tosefta
* Babylonian Talmud (Bavli)
* Jerusalem Talmud (Yerushalmi)

v0.2 will include:
* Midrashim
* Geonim
* Rambam

The source texts are already available as clean digital Hebrew text.

No OCR is required.

There is no English corpus initially.

## Core behavior

A user asks a question in Hebrew.

The system should:

1. Find the most relevant passages in the corpus.
2. Provide those passages to the LLM.
3. Generate a concise answer based only on those passages.
4. Clearly cite the sources used.
5. Allow the user to inspect the original Hebrew text.

If the available sources do not provide enough information to answer the question, the system should say so rather than speculate.

## Chunking

Use meaningful textual units rather than arbitrary fixed-size chunks.

Examples:

* Mishnah → individual mishnah
* Tosefta → individual unit
* Bavli → sugya
* Yerushalmi → sugya
* Rambam → halacha
* Midrashim → meaningful section
* Geonim → responsum or meaningful section

Long units may be divided when necessary while preserving their source metadata.

## Answer philosophy

The application should prioritize **source fidelity over reasoning**.

It should:

* summarize what each source says
* quote relevant Hebrew passages when useful
* distinguish between different sources
* identify disagreements rather than resolve them
* never fabricate citations
* never claim that a source says something that it does not

The system should avoid presenting its own conclusions as if they came from the sources.

## Scope

Keep the initial product focused on:

**Question → Relevant sources → Source-grounded answer → Citations**

Avoid unnecessary features or complexity that don't directly improve this core functionality.

The architecture should nevertheless allow additional texts, retrieval methods, models, and features to be added later.
