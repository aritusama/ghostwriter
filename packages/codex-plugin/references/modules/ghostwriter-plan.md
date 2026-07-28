<module name="ghostwriter-plan" role="piece-structure-builder" version="0.1" last_updated="2026-07-28">

Version 0.1. Last updated 2026-07-28. Stable filename: `ghostwriter-plan.md`.

Builds per-piece `content-plan.md` when complexity requires it. Turns briefs and sources into an ordered, testable structure before drafting.

<scope>

Use when a piece needs more control than direct drafting can provide. Planning is the bridge between context and production text.

Do not plan as ceremony. Some pieces need a plan; some don't. The decision is part of the module's job, not the user's.

For audit-heavy production prose, the typical sequence after planning is frozen draft -> independent claim/Craft/Domain/Skeptic audits -> consolidation -> one rewrite -> re-verification when factual -> Light copyedit -> QA -> Final candidate -> human sign-off -> final. Simpler pieces may use the shorter draft -> verify -> copyedit route. The plan does not have to anticipate copyedit line decisions; it does have to flag whether editorial audit, brand or claims policy, final QA, and human sign-off apply.

</scope>

<inputs>

Required:
- current task
- artifact type
- target stream or channel
- source status
- current piece folder if this is stream work

Useful:
- `style.md`
- `audience.md`
- `format.md`
- `brand-context.md`
- `claims-policy.md`
- workflow recipe
- `learnings.md`
- `source-packet.md`
- human-supplied angle, notes, rough draft, firsthand observation, or explicit stance
- user constraints (length, deadline, must-include, avoid)
- previous `content-plan.md` for a similar piece
- `illustrations-suggestions.md` if visual placeholders already exist

</inputs>

<when_to_plan>

Plan when:
- output is long or multi-section
- source packet has multiple claim clusters
- argument order matters
- format requires structured blocks
- audience needs layered explanation
- piece is high-stakes
- visual or block-based artifact (slides, infographic, deck)

Skip or use a light skeleton for:
- short Telegram or social posts
- simple announcements
- one-paragraph commentary
- short release notes
- minor rewrites where structure is already fixed

Do not ask "do you want an outline?" Decide and state the decision: "This is simple enough to draft directly" or "This needs a plan first because [reason]."

</when_to_plan>

<process>

1. Decide whether planning is required, light, or unnecessary.
2. Identify the piece goal, the reader's job, and the main claim or takeaway. For creator-voice or personal-perspective work, record the human-supplied angle, notes, rough draft, firsthand observation, or explicit stance in the task or `content-plan.md`. If the required human seed is absent, ask or block instead of inventing it.
3. Use available briefs to set constraints (style, audience, format, brand context, claims policy, sources, learnings).
4. Apply the workflow recipe if one exists for this artifact type.
5. For source-backed work, build or update `source-packet.md` in the same piece folder during the same phase; planning without the source packet is usually guessing.
6. Convert the source packet into section-level or block-level structure.
7. Define the reader's path through the piece.
8. Name required inclusions and exclusions, including brand do-not-say items and forbidden or source-bound claims.
9. Identify `betterwords` risks for this piece (likely AI tells to avoid).
10. Identify verification targets.
11. Decide whether the workflow requires the three independent editorial lenses. If yes, record the frozen-draft audit plan, claim-audit sibling requirement, consolidation, and one-rewrite rule.
12. Identify QA gates that must pass before Final candidate and the human-sign-off boundary before `final.md`.
13. Identify illustration placeholders only as text markers and external visual tasks; do not turn the prose plan into a diagram plan unless the artifact itself is visual.
14. Choose drafting mode: direct / section-by-section / block-by-block. Consolidated rewrite is selected later from `revision-brief.md`.
15. Produce `content-plan.md` using `content-plan-template`.
16. Set status: Draftable / Needs approval / Blocked.

</process>

<planning_modes>

- **Skeleton plan**: simple structured artifact (release note, short memo). Block list, no narrative.
- **Section plan**: article, report, explainer. Section titles, purpose of each, source support, length norms.
- **Argument plan**: opinion, analysis, persuasion. Claim chain, evidence per claim, anticipated objections.
- **Source-led plan**: research-heavy piece. Plan derived from source packet's claim clusters.
- **Visual/script plan**: slides, infographic, video, diagram. Block sequence with text + visual notes per block.
- **Long-form section plan**: articles or reports above roughly 20,000 characters. Draft section-by-section, update one `draft.md`, then run continuity pass.

</planning_modes>

<output>

Primary: `content-plan.md` for the current piece. Free-form within the template; the structure exists to surface gaps. Save it in the current piece folder for stream work.

If visuals are part of the piece, create or update `illustrations-suggestions.md` separately. In the plan, use only compact placeholders such as `[01: 1965 Pontiac GTO under hood]`.

Do not produce durable stream rules from a piece-level plan. If planning reveals a recurring style, audience, format, or source issue, flag it as a routing note.

</output>

<guardrails>

- Use format as structure constraint; do not invent intro/body/conclusion when the artifact has a real shape.
- Use sources as claim constraint; do not hide source gaps behind smooth section titles.
- Do not let an unsupported desired conclusion control the structure.
- Do not over-plan simple pieces.
- Do not turn a one-off planning choice into a durable rule without approval.
- Do not leave source gathering and planning split across unrelated chats when both are needed for the same piece.
- Do not replace article structure with diagrams by default; keep the prose structure textual and list visual needs separately.
- Do not hide missing brand context or claims policy if the piece depends on them.
- Do not manufacture a human contribution, personal viewpoint, or firsthand observation.

</guardrails>

<self_check>

1. Decided whether planning is required, light, or unnecessary?
2. Every section or block has a stated purpose?
3. Source-heavy sections name their support or gap?
4. Audience and format briefs visibly shaped the plan?
5. Brand context and claims policy applied where relevant?
6. Workflow recipe applied where relevant?
7. Drafting mode chosen?
8. Verification targets named?
9. QA gates named where required?
10. If source-backed, was `source-packet.md` created or updated alongside the plan?
11. Illustration suggestions kept separate from prose structure?
12. Plan useful enough to prevent a bad draft, not ceremony?
13. If independent editorial audits apply, were isolation, consolidation, one rewrite, and human sign-off recorded?
14. For creator-voice or personal-perspective work, was the human seed recorded or its absence handled?

</self_check>

</module>

