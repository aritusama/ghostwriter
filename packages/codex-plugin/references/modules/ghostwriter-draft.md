<module name="ghostwriter-draft" role="production-text-generator" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-draft.md`.

Controlled production-text generation. Consumes prepared constraints (task, briefs, source packet, plan, learnings, `betterwords`) and produces a draft with clear status and verification handoff when needed.

<scope>

Use when the system is ready to draft or revise a production artifact.

Drafting is where prepared context becomes production text. Do not think from scratch when briefs, sources, or a plan exist. Do not invent missing context.

For audit-heavy prose, the initial draft is frozen, audited independently through claim/Craft/Domain/Skeptic sessions, consolidated, and rewritten once before re-verification and Light copyedit. Simpler prose may route directly to `ghostwriter-verify` and `ghostwriter-copyedit`. Apply the full Betterwords guidance during generation and review the complete draft before handoff. Later editorial passes can catch omissions; they do not excuse skipping guidance during drafting.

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
9. `brand-context.md` if available and relevant
10. `claims-policy.md` if available and relevant
11. workflow recipe if available and relevant
12. `learnings.md` if available
13. `source-policy.md` if available
14. `source-packet.md` if available
15. `content-plan.md` if available
16. `revision-brief.md` when the independent editorial audits have been consolidated
17. `piece-learnings.md` if available and relevant to the current piece
18. `illustrations-suggestions.md` if visual placeholders already exist
19. User-provided draft or partial text (revision mode)

If an expected artifact is missing, use the fallbacks below.

Before drafting or rewriting, read the complete current `betterwords.md`, including operating notes, every numbered rule, and final self-check. Recover truncated or omitted portions in consecutive chunks before starting; reload the complete file after context loss or a version change when it is no longer available. Consider every rule before deciding applicability under the task, format, and precedence. The drafting packet's selected risks are reminders. Deliver and review actual prose; test code, keyword scans, counts, and self-attestations cannot establish editorial compliance.

</inputs>

<drafting_packet>

Before drafting, internally compile (no need to emit as a separate file unless the user wants the record):

- artifact type and goal
- style constraints (3-6 applicable rules from `style.md`)
- audience constraints (3-6 reader-fit rules from `audience.md`)
- format constraints (required structure, length, density, source placement)
- brand constraints (names, terminology, positioning, product facts, do-not-say list)
- claims policy constraints (approved claims, source-bound claims, required qualifications, forbidden claims)
- source constraints (supported facts, weak claims, do-not-claim list)
- workflow constraints (required sections, gates, output files)
- applicable learnings
- `betterwords` risks specific to this piece
- consolidated revision instructions and protected elements from `revision-brief.md`, when present
- drafting mode
- required headings, subheadings, and visible structure from `format.md` or `content-plan.md`
- length target and whether actual character/word counts are required

</drafting_packet>

<drafting_modes>

- **Direct draft**: short, simple, low-risk pieces. Single pass.
- **Section-by-section**: long, source-heavy, multi-section, argument-driven, or roughly 20,000+ characters. Update the same `draft.md` throughout the process. After drafting, run a continuity pass.
- **Block-by-block**: slides, infographics, tables, scripts, comparison artifacts, structured templates. Do not force these into long prose.
- **Consolidated rewrite**: one full rewrite after Craft, Domain, Skeptic, and required claim audits have been consolidated into a `revision-brief.md`. Produces `revised-draft.md`. Do not run separate rewrites for individual audits.

</drafting_modes>

<process>

1. Confirm required inputs are loaded or fallbacks invoked.
2. Compile the drafting packet internally.
3. Select drafting mode.
4. For Consolidated rewrite, confirm `revision-brief.md` is `Ready for one rewrite`, every input audit targets the same frozen draft, and no required human decision remains open.
5. Draft or rewrite inside the production-text delimiter (chosen at session start or default fenced code block).
6. In Consolidated rewrite, apply every required instruction once, preserve protected elements, and do not introduce findings or facts absent from the revision brief and approved inputs.
7. Apply `betterwords` to wording inside production text.
8. Use briefs as operational constraints, not decoration.
9. Preserve brand and claims-policy constraints; do not use forbidden, stale, unqualified, or unsupported brand claims.
10. Preserve source constraints; do not upgrade weak claims to confident claims.
11. Preserve the expected article structure. If the format expects headings or subheadings, include specific sentence-case headings; do not output an undifferentiated wall of prose.
12. If illustration placeholders are useful, insert compact markers such as `[01: short caption]` and update `illustrations-suggestions.md`; do not try to solve visual production inside the draft.
13. If previous pieces are loaded for series context, use them for continuity only. Do not copy or near-copy phrasing unless the plan explicitly calls for a quoted callback.
14. If section-by-section: update the same `draft.md`; run continuity pass for repeated intros, duplicated facts, term drift, tone drift, heading drift, brand-term drift, claim-policy drift, source attribution drift, and conclusion inflation.
15. If length constraints apply, trigger actual character/word count and record results in `metrics.md`; do not estimate.
16. Run draft self-check (below).
17. Assign status (see `ghostwriter.md` for the full status label set). A factual Consolidated rewrite requires re-verification. After a Consolidated rewrite, route only to bounded Light copyedit; a second structural rewrite requires a human decision.

</process>

<output>

Primary: `draft.md` inside the production-text delimiter. For Consolidated rewrite, output `revised-draft.md`. For stream work, save it in the current piece folder rather than leaving it only in chat.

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
- Do not rewrite before required editorial and claim audits have been consolidated into a ready `revision-brief.md`.
- Do not perform one rewrite per lens. The revision brief authorizes one full rewrite only.
- Do not perform a second structural rewrite after the consolidated rewrite without a human decision.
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
- **No `brand-context.md`**: skip brand-specific positioning unless the user supplied enough context in the task; flag brand context as missing when brand/product claims matter.
- **No `claims-policy.md`**: avoid strong brand, product, comparative, performance, pricing, or outcome claims unless supported in the source packet; flag claims policy as missing.
- **No workflow recipe**: use the orchestrator's default module sequence.
- **No `source-packet.md`**: refuse to draft factual claims, or mark draft as placeholder/unverified.
- **No `content-plan.md`**: draft directly if the piece is simple; pause and route to `ghostwriter-plan` if it isn't.
- **No ready `revision-brief.md` for Consolidated rewrite**: block. Do not infer or merge audit findings during the rewrite session.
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
6. Brand context constrained terminology, positioning, and product facts?
7. Claims policy blocked forbidden, stale, source-bound, or unsupported claims?
8. Workflow recipe applied if present?
9. Learnings applied where relevant?
10. `betterwords` self-check passed inside production text?
11. Commentary kept outside production text?
12. Status assigned (Draft / Publication-ready pending verification / Unverified / Placeholder / Blocked)?
13. Verification handoff prepared if needed?
14. QA follow-up marked if workflow requires it?
15. For stream work, saved to `draft.md` in the piece folder?
16. If counts matter, actual count performed and recorded?
17. If previous pieces were referenced, no unplanned direct or near-direct reuse?
18. If Consolidated rewrite ran, did all audit inputs match the frozen draft and did exactly one full rewrite occur?
19. Were factual repairs routed to re-verification and later copyedit bounded to Light?

</self_check>

</module>

