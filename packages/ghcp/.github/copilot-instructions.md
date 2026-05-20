# Copilot workspace instructions

This workspace contains the Ghostwriter writing system as Agent Skills.

- For durable writing tasks, load the relevant skill from `.agents/skills`.
- Use `ghostwriter` for PM docs, product text, articles, memos, release notes, specs, source-backed drafting, verification, copyediting, and stream onboarding.
- Use `betterwords` for a lightweight production-text quality pass when the full Ghostwriter workflow is unnecessary.
- Use `straightwords` only when the user explicitly asks for that conversational register.
- Do not load the whole Ghostwriter reference set by default. Follow each skill's progressive loading instructions.
- Source truth beats style. Do not polish weak evidence into a stronger claim.
- Ask before updating durable stream artifacts such as `style.md`, `audience.md`, `format.md`, `learnings.md`, or `source-policy.md`.
- Default to one project = one stream. Do not read another stream's files as reference unless the user explicitly approves cross-stream derivation.
- For stream pieces, save outputs in `streams/[stream-name]/pieces/[0001_short label]/`; do not return full-flow results only in chat.
- Keep process artifact tags inside Markdown HTML comments. Use normal visible Markdown for headings, tables, and bullets.
- When length matters, run an actual production-text count and save it in `metrics.md`; do not estimate.
