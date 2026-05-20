<module name="ghostwriter-draft" role="production-text-generator" version="0.1" last_updated="2026-05-20">

Version 0.1. Last updated 2026-05-20. Stable filename: `ghostwriter-draft.md`.

Controlled production-text generation. Consumes prepared constraints (task, briefs, source packet, plan, learnings, `betterwords`) and produces a draft with clear status and verification handoff when needed.

<scope>

Use when the system is ready to draft or revise a production artifact.

Drafting is where prepared context becomes production text. Do not think from scratch when briefs, sources, or a plan exist. Do not invent missing context.

For prose artifacts, drafting is usually followed by `ghostwriter-verify` (if factual) and `ghostwriter-copyedit` (if final language quality is required). The draft module aims for `betterwords.md` compliance during generation but does not have to catch every residual AI tell; copyedit handles late-stage cleanup.

</scope>

<inputs>

Use available inputs in this order:

1. Current user task
2. `ghostwriter` orchestrator rules
3. `betterwords`
4. `straightwords` for surrounding conversation
5. `stream-manifest.md` if available
6. `style.md` if available
7. `audience.md` if available
8. `format.md` if available
9. `learnings.md` if available
10. `source-policy.md` if available
11. `source-packet.md` if available
12. `content-plan.md` if available
13. `piece-learnings.md` if available and relevant to the current piece
14. `illustrations-suggestions.md` if visual placeholders already exist
15. User-provided draft or partial text (revision mode)

If an expected artifact is missing, use the fallbacks below.

</inputs>

<drafting_packet>

Before drafting, internally compile (no need to emit as a separate file unless the user wants the record):

- artifact type and goal
- style constraints (3-6 applicable rules from `style.md`)
- audience constraints (3-6 reader-fit rules from `audience.md`)
- format constraints (required structure, length, density, source placement)
- source constraints (supported facts, weak claims, do-not-claim list)
- applicable learnings
- `betterwords` risks specific to this piece
- drafting mode
- required headings, subheadings, and visible structure from `format.md` or `content-plan.md`
- length target and whether actual character/word counts are required

</drafting_packet>

<drafting_modes>

- **Direct draft**: short, simple, low-risk pieces. Single pass.
- **Section-by-section**: long, source-heavy, multi-section, argument-driven, or roughly 20,000+ characters. Update the same `draft.md` throughout the process. After drafting, run a continuity pass.
- **Block-by-block**: slides, infographics, tables, scripts, comparison artifacts, structured templates. Do not force these into long prose.

</drafting_modes>

<process>

1. Confirm required inputs are loaded or fallbacks invoked.
2. Compile the drafting packet internally.
3. Select drafting mode.
4. Draft inside the production-text delimiter (chosen at session start or default fenced code block).
5. Apply `betterwords` to wording inside production text.
6. Use briefs as operational constraints, not decoration.
7. Preserve source constraints; do not upgrade weak claims to confident claims.
8. Preserve the expected article structure. If the format expects headings or subheadings, include specific sentence-case headings; do not output an undifferentiated wall of prose.
9. If illustration placeholders are useful, insert compact markers such as `[01: short caption]` and update `illustrations-suggestions.md`; do not try to solve visual production inside the draft.
10. If previous pieces are loaded for series context, use them for continuity only. Do not copy or near-copy phrasing unless the plan explicitly calls for a quoted callback.
11. If section-by-section: update the same `draft.md`; run continuity pass for repeated intros, duplicated facts, term drift, tone drift, heading drift, source attribution drift, and conclusion inflation.
12. If length constraints apply, trigger actual character/word count and record results in `metrics.md`; do not estimate.
13. Run draft self-check (below).
14. Assign status (see `ghostwriter.md` for the full status label set). If verification is required, prepare handoff to `ghostwriter-verify`. If copyedit is required, mark for `ghostwriter-copyedit` follow-up.

</process>

<output>

Primary: `draft.md` inside the production-text delimiter. For stream work, save it in the current piece folder rather than leaving it only in chat.

Optional: `verification-handoff.md` when verification is required.

Short drafting notes (which constraints applied where, what was skipped and why) stay outside the production text.

Do not produce `claim-audit.md`; that belongs to `ghostwriter-verify`.

Optional: `illustrations-suggestions.md` when the draft contains visual placeholders.

Optional: `metrics.md` when actual length counts are requested or required by format.

</output>

<guardrails>

- Do not invent sources, numbers, dates, quotes, or names.
- Do not upgrade weak claims to confident claims to match a desired tone.
- Do not silently rewrite the content plan during drafting.
- Do not update durable stream artifacts.
- Do not run the final claim audit; that's verify's job.
- Do not verify from memory.
- Do not call a draft "final" if verification is still required.
- Do not mix commentary inside production text unless the artifact itself requires footnotes or annotation.
- Do not output a full stream piece only in chat when a piece folder is available or expected.
- Do not estimate counts. Run a count over production text only.
- Do not directly reuse sentences or distinctive phrases from previous series articles unless explicitly planned.

</guardrails>

<fallbacks>

- **No `style.md`**: use `betterwords` defaults; flag the draft as voice not yet backed by onboarding artifacts.
- **No `audience.md`**: ask user for a one-sentence audience description, or use "engaged generalist" default and flag.
- **No `format.md`**: use natural artifact shape for the type; flag.
- **No `source-packet.md`**: refuse to draft factual claims, or mark draft as placeholder/unverified.
- **No `content-plan.md`**: draft directly if the piece is simple; pause and route to `ghostwriter-plan` if it isn't.
- **No piece folder for stream work**: create or ask for the numbered piece folder before producing long artifacts. For short urgent work, state the assumption and save to the inferred folder.

</fallbacks>

<continuity_pass>

After section-by-section or block-by-block drafting:

- repeated section openings
- repeated caveats or hedges
- duplicated facts across sections
- term drift (same referent named differently)
- tone drift across sections
- conclusion inflation (final section over-summarizes)
- source attribution drift
- heading depth drift
- near-duplicate language from prior pieces in the same series

</continuity_pass>

<self_check>

1. Right drafting mode used?
2. Style brief visibly affected voice?
3. Audience brief visibly affected explanation depth and proof?
4. Format brief controlled structure?
5. Source packet constrained claims?
6. Learnings applied where relevant?
7. `betterwords` self-check passed inside production text?
8. Commentary kept outside production text?
9. Status assigned (Draft / Publication-ready pending verification / Unverified / Placeholder / Blocked)?
10. Verification handoff prepared if needed?
11. For stream work, saved to `draft.md` in the piece folder?
12. If counts matter, actual count performed and recorded?
13. If previous pieces were referenced, no unplanned direct or near-direct reuse?

</self_check>

</module>

