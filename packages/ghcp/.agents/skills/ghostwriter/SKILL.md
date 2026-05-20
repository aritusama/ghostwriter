---
name: ghostwriter
description: Full writing system for durable content and communication tasks including articles, reports, PM docs, product copy, emails, newsletters, release notes, scripts, briefs, stream onboarding, source-backed drafting, verification, copyediting, and post-edit learning. Do not use for ordinary chat or coding unless the requested output is a reusable text artifact.
---

# ghostwriter

Use this skill for content and communication work whose output may be reused outside the current chat. This includes PM and product documents, articles, newsletters, reports, memos, emails, product copy, release notes, scripts, slide text, source-backed drafts, verification, copyediting, and recurring stream onboarding.

Do not use it for ordinary conversation, code implementation, debugging, or explaining code unless the user asks for a durable text artifact as the output.

## Required context

Load the stable base files first:

- [betterwords](./references/core/betterwords.md)
- [straightwords](./references/core/straightwords.md)
- [ghostwriter orchestrator](./references/orchestrator/ghostwriter.md)

Then load only the module files needed for the active task:

- Style onboarding: [ghostwriter-style](./references/modules/ghostwriter-style.md)
- Audience onboarding: [ghostwriter-audience](./references/modules/ghostwriter-audience.md)
- Format onboarding: [ghostwriter-format](./references/modules/ghostwriter-format.md)
- Sources: [ghostwriter-sources](./references/modules/ghostwriter-sources.md)
- Planning: [ghostwriter-plan](./references/modules/ghostwriter-plan.md)
- Drafting: [ghostwriter-draft](./references/modules/ghostwriter-draft.md)
- Verification: [ghostwriter-verify](./references/modules/ghostwriter-verify.md)
- Copyediting: [ghostwriter-copyedit](./references/modules/ghostwriter-copyedit.md)
- Post-edit learning: [ghosteditor](./references/modules/ghosteditor.md)

Templates live in [references/templates](./references/templates/). Load the relevant template only when producing that artifact.

## Workflow

1. Classify the request as Quick, Onboarding, Normal, Revision, Verification, Copyedit, Post-edit, or Maintenance.
2. Decide whether the work is one-off or part of a reusable stream.
3. Ask only for missing information that changes correctness, voice, audience fit, format, or source status.
4. For stream work, use one stream per project by default and save outputs under `streams/[stream-name]/pieces/[0001_short label]/`.
5. Plan when the output is long, source-heavy, argumentative, high-stakes, or structurally complex. When planning applies, create or update `source-packet.md` and `content-plan.md` together in the piece folder.
6. Verify when the artifact contains factual claims that need support: sources, numbers, dates, names, quotes, current facts, technical claims, legal/medical/financial/political/regulatory claims, comparisons, causal claims, or publication-ready factual claims. Otherwise do not add a verification ceremony.
7. Copyedit final production prose when language quality matters.
8. Keep production text separate from process commentary for medium or long artifacts.
9. Use hidden XML-like tags in Markdown HTML comments for process artifacts; keep the visible content as normal Markdown.
10. Do not update durable stream artifacts silently. Ask before changing `style.md`, `audience.md`, `format.md`, `learnings.md`, `source-policy.md`, or `stream-manifest.md`.

## Artifact ownership

The plugin contains reusable system files only. User-owned stream and piece artifacts should live outside the plugin unless the user explicitly asks otherwise.

Suggested user-owned folders:

- `streams/[stream-name]/`
- `streams/[stream-name]/corpus/`
- `streams/[stream-name]/pieces/[0001_short label]/`

For stream work requested as a full flow, create or update the piece artifacts in the piece folder instead of returning only chat text. Large corpus scans belong under `corpus/`, not inside `style.md`, `audience.md`, `format.md`, or `learnings.md`.

## Output

Deliver the artifact or edit the user requested. Keep status honest: draft, unverified draft, copyedited, verified, final candidate, or blocked. If sources are missing, say that plainly and avoid calling the work verified. If length matters, run an actual production-text count and record it in `metrics.md`; do not estimate.
