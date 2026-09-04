---
name: ghostwriter
description: Full writing system for durable content and communication tasks including articles, reports, PM docs, product copy, emails, newsletters, release notes, scripts, briefs, stream onboarding, source-backed drafting, independent editorial audits, verification, copyediting, human sign-off, and post-edit learning. Do not use for ordinary chat or coding unless the requested output is a reusable text artifact.
---

# ghostwriter

Use this skill for content and communication work whose output may be reused outside the current chat. This includes PM and product documents, articles, newsletters, reports, memos, emails, product copy, release notes, scripts, slide text, source-backed drafts, verification, copyediting, and recurring stream onboarding.

Do not use it for ordinary conversation, code implementation, debugging, or explaining code unless the user asks for a durable text artifact as the output.

## Required context

Load the stable base files first:

- `../../references/core/betterwords.md`
- `../../references/core/straightwords.md`
- `../../references/orchestrator/ghostwriter.md`

Read the complete current Betterwords core before producing or auditing text, including operating notes, all numbered rules, and final self-check. Recover omitted or truncated portions in consecutive chunks first; summaries, head-and-tail excerpts, search hits, and remembered rules are insufficient. Reload after context loss or version changes when needed. Consider every rule under the task, format, and precedence, apply it while writing, and review the complete deliverable. Mechanical checks cannot establish editorial compliance.

Then load only the module files needed for the active task:

- Style onboarding: `../../references/modules/ghostwriter-style.md`
- Audience onboarding: `../../references/modules/ghostwriter-audience.md`
- Format onboarding: `../../references/modules/ghostwriter-format.md`
- Technical English for procedures, manuals, and factual technical documentation: `../../references/core/technicalwords.md`
- Full ASD-STE100 review when explicitly required: `../../references/modules/ghostwriter-ste.md`
- Brand context and claims policy: `../../references/modules/ghostwriter-brand.md`
- Workflow recipes: `../../references/modules/ghostwriter-workflow.md`
- Sources: `../../references/modules/ghostwriter-sources.md`
- Planning: `../../references/modules/ghostwriter-plan.md`
- Drafting: `../../references/modules/ghostwriter-draft.md`
- Verification: `../../references/modules/ghostwriter-verify.md`
- Independent Craft, Domain, and Skeptic audits: `../../references/modules/ghostwriter-editorial-audit.md`
- Copyediting: `../../references/modules/ghostwriter-copyedit.md`
- Final QA: `../../references/modules/ghostwriter-qa.md`
- Post-edit learning: `../../references/modules/ghosteditor.md`

Templates live in `../../references/templates/`. Load the relevant template only when producing that artifact.

## Workflow

1. Classify the request as Quick, Onboarding, Brand, Workflow, Normal, Revision, Verification, Editorial audit, Copyedit, QA, Post-edit, or Maintenance.
2. Route procedures, manuals, maintenance and operating instructions, safety instructions, troubleshooting, specifications, and factual technical descriptions to the Technicalwords skill. It uses the lightweight `technicalwords.md` profile by default. Add `ghostwriter-ste.md` only when ASD-STE100 compliance or full review under Ghostwriter controls is explicit. Route other one-off drafting, rewriting, line editing, or writing-pattern audits directly to Betterwords when those controls are unnecessary. Otherwise decide whether the work is one-off or part of a reusable stream.
3. Ask only for missing information that changes correctness, voice, audience fit, format, or source status.
4. For stream work, use one stream per project by default and save outputs under `streams/[stream-name]/pieces/[0001_short label]/`.
5. Plan when the output is long, source-heavy, argumentative, high-stakes, or structurally complex. When planning applies, create or update `source-packet.md` and `content-plan.md` together in the piece folder. For creator-voice or personal-perspective work, record the human-supplied angle, notes, rough draft, firsthand observation, or explicit stance there; never invent it.
6. Verify when the artifact contains factual claims that need support: sources, numbers, dates, names, quotes, current facts, technical claims, legal/medical/financial/political/regulatory claims, comparisons, causal claims, or publication-ready factual claims. Otherwise do not add a verification ceremony.
7. Use `brand-context.md` and `claims-policy.md` for brand, product, client, campaign, terminology, offer, competitor, or claim-sensitive work.
8. Use workflow recipes when the stream has a repeatable artifact type or the user asks for a content workflow.
9. When a workflow requires independent editorial audit, freeze the draft and run Craft, Domain, and Skeptic in three separate fresh sibling sessions. Run claim Audit-only verification alongside them when factual, consolidate all required audits into `revision-brief.md`, then perform one full rewrite.
10. After the consolidated rewrite, use bounded Light copyedit. A second structural rewrite requires human direction.
11. Run final QA when the workflow requires publish readiness, brand/claims gates matter, or the user asks whether a piece is ready. In a fresh session when possible, decompose the current task and recipe into atomic acceptance claims and require observed evidence or a stated review basis for every required claim. Machine QA yields Final candidate only.
12. Create `final.md` only after explicit human sign-off on the exact candidate is recorded in `qa-report.md`. For public creator-voice work, approval follows manual line review and records that review basis.
13. Keep production text separate from process commentary for medium or long artifacts.
14. Use hidden XML-like tags in Markdown HTML comments for process artifacts; keep the visible content as normal Markdown.
15. Do not update durable stream artifacts silently. Ask before changing `style.md`, `audience.md`, `format.md`, `brand-context.md`, `claims-policy.md`, `learnings.md`, `source-policy.md`, `stream-manifest.md`, or workflow recipes.

## Artifact ownership

The plugin contains reusable system files only. User-owned stream and piece artifacts should live outside the plugin unless the user explicitly asks otherwise.

Suggested user-owned folders:

- `streams/[stream-name]/`
- `streams/[stream-name]/corpus/`
- `streams/[stream-name]/workflows/`
- `streams/[stream-name]/pieces/[0001_short label]/`

For stream work requested as a full flow, create or update the piece artifacts in the piece folder instead of returning only chat text. Large corpus scans belong under `corpus/`, not inside `style.md`, `audience.md`, `format.md`, or `learnings.md`.

## Output

Deliver the artifact or edit the user requested. Keep status honest: draft, unverified draft, audited, revision brief ready, copyedited, verified, final candidate, final, or blocked. Never use final without current human sign-off. If sources are missing, say that plainly and avoid calling the work verified. If length matters, run an actual production-text count and record it in `metrics.md`; do not estimate.
