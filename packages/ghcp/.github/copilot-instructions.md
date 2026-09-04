# Copilot workspace instructions

This workspace contains the Ghostwriter writing system as Agent Skills.

- For durable writing tasks, load the relevant skill from `.agents/skills`.
- Use `ghostwriter` for PM docs, product text, articles, memos, release notes, specs, source-backed drafting, verification, isolated editorial audits, copyediting, brand context, claims policy, workflow recipes, final QA, human sign-off, and stream onboarding.
- Use `betterwords` for one-off drafting, rewriting, line editing, or writing-pattern audits when stream state, sources, and Ghostwriter gates are unnecessary. Audit findings quote exact excerpts, cite the rule and named pattern, propose concise corrections, and do not infer authorship.
- Use `technicalwords` for procedures, manuals, instructions, troubleshooting, specifications, and factual technical descriptions. Its lightweight profile is the default. Add `ghostwriter-ste.md` and the official standard only when ASD-STE100 compliance under Ghostwriter controls is explicit.
- Use `straightwords` only when the user explicitly asks for that conversational register.
- Select Ghostwriter modules for the active task. Read the Betterwords core completely before drafting, editing, or auditing; recover omitted sections and restore lost context before work. Consider every rule, apply it contextually while writing, and review the entire deliverable. A selected checklist or mechanical scan cannot replace this editorial work.
- Source truth beats style. Do not polish weak evidence into a stronger claim.
- Ask before updating durable stream artifacts such as `style.md`, `audience.md`, `format.md`, `brand-context.md`, `claims-policy.md`, `learnings.md`, `source-policy.md`, or workflow recipes.
- Default to one project = one stream. Do not read another stream's files as reference unless the user explicitly approves cross-stream derivation.
- For stream pieces, save outputs in `streams/[stream-name]/pieces/[0001_short label]/`; do not return full-flow results only in chat.
- Keep process artifact tags inside Markdown HTML comments. Use normal visible Markdown for headings, tables, and bullets.
- When length matters, run an actual production-text count and save it in `metrics.md`; do not estimate.
- When a workflow requires Craft, Domain, and Skeptic audits, run them in three separate fresh sibling sessions against one frozen draft. Consolidate afterward and perform one full rewrite.
- Final QA decomposes the current task and recipe into atomic acceptance claims. A required claim passes only with observed evidence or a stated review basis; missing evidence is Fail or Blocked.
- Machine QA stops at Final candidate. Create `final.md` only after explicit human sign-off on the exact candidate is recorded in `qa-report.md`.
- Creator-voice or personal-perspective work requires a recorded human seed. Public creator-voice sign-off follows manual line review and records that review basis.
