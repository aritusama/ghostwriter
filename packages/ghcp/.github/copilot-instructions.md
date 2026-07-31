# Copilot workspace instructions

This workspace contains the Ghostwriter writing system as Agent Skills.

- For durable writing tasks, load the relevant skill from `.agents/skills`.
- Use `ghostwriter` for PM docs, product text, articles, memos, release notes, specs, source-backed drafting, verification, isolated editorial audits, copyediting, brand context, claims policy, workflow recipes, final QA, human sign-off, and stream onboarding.
- Use `betterwords` for one-off drafting, rewriting, line editing, or writing-pattern audits when stream state, sources, and Ghostwriter gates are unnecessary. Audit findings quote exact excerpts, cite the rule and named pattern, propose concise corrections, and do not infer authorship.
- Use `simplified-technical-english` only when the user or a governing brief explicitly requires STE or ASD-STE100. It is optional inside Ghostwriter and does not replace the official standard or controlled dictionary.
- Use `straightwords` only when the user explicitly asks for that conversational register.
- Do not load the whole Ghostwriter reference set by default. Follow each skill's progressive loading instructions.
- Source truth beats style. Do not polish weak evidence into a stronger claim.
- Ask before updating durable stream artifacts such as `style.md`, `audience.md`, `format.md`, `brand-context.md`, `claims-policy.md`, `learnings.md`, `source-policy.md`, or workflow recipes.
- Default to one project = one stream. Do not read another stream's files as reference unless the user explicitly approves cross-stream derivation.
- For stream pieces, save outputs in `streams/[stream-name]/pieces/[0001_short label]/`; do not return full-flow results only in chat.
- Keep process artifact tags inside Markdown HTML comments. Use normal visible Markdown for headings, tables, and bullets.
- When length matters, run an actual production-text count and save it in `metrics.md`; do not estimate.
- When a workflow requires Craft, Domain, and Skeptic audits, run them in three separate fresh sibling sessions against one frozen draft. Consolidate afterward and perform one full rewrite.
- Machine QA stops at Final candidate. Create `final.md` only after explicit human sign-off on the exact candidate is recorded in `qa-report.md`.
- Creator-voice or personal-perspective work requires a recorded human seed. Public creator-voice sign-off follows manual line review and records that review basis.
