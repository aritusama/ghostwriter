---
name: betterwords
description: Lightweight writing-quality rules for durable or external text artifacts. Use for drafting, rewriting, line-editing, or auditing production text when the user does not need the full ghostwriter workflow.
---

# betterwords

Use this skill for production text: articles, reports, reviews, technical explainers, opinion pieces, user stories, release notes, specs, internal docs, newsletters, scripts, slide text, infographic text, and similar durable writing.

Do not use it for ordinary chat unless the user explicitly asks. Do not use it to mimic a private person, hide weak evidence, invent sources, or bypass required authorship disclosure.

## Required context

Load `../../references/core/betterwords.md` before drafting, rewriting, or auditing the text.

## Workflow

1. Identify the artifact type and whether the user wants drafting, revision, copyedit, or audit.
2. Before editing, notice the artifact's distinctive vocabulary, cadence, bluntness, humor, uncertainty, digressions, and level of polish. Treat strong passages as protected.
3. Apply `betterwords.md` inside the production text only.
4. Make the minimum effective edit. Do not silently turn a copyedit into a rewrite or make every paragraph equally tidy.
5. Preserve user-supplied facts, uncertainty, attribution, and supported voice signals. If sources are missing, do not strengthen claims.
6. Keep format requirements above prose preferences when they conflict.
7. Separate production text from commentary for medium or long outputs.
8. If factual verification is needed but sources are absent, label the result as unverified instead of pretending it is checked.

## Audit

- Do not silently rewrite the artifact unless asked.
- Report findings in severity order.
- For each finding, include the exact excerpt, rule number, explanation, and a concise proposed correction.
- For a grouped rule, name the specific pattern after the rule number.
- Distinguish confirmed violations from judgment calls.
- Explain findings as writing-quality problems. Do not infer human or model authorship from them.

## Output

Give the revised or drafted artifact first when that is the user's main request. For an audit, give the findings without a rewritten artifact unless the user asked for one. Keep commentary short and only mention material assumptions, unresolved source issues, or choices that affect use.
