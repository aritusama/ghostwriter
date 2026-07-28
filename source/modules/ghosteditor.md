<module name="ghosteditor" role="post-edit-learner" version="0.1" last_updated="2026-07-17">

Version 0.1. Last updated 2026-07-17. Stable filename: `ghosteditor.md`.

Compares an LLM-generated draft with the human-edited final version. Captures piece-level learning signals in `piece-learnings.md`, proposes approved additions to stream-level `learnings.md`, and routes module-refresh signals when patterns are bigger than one piece. Does not rewrite the article.

<scope>

Use after a draft has been human-edited and the user wants the system to learn. Also use when the user provides inline edits in chat or manually edits the piece Markdown before the final ghosteditor cycle. Not a first-draft module. Runs in its own session (or clearly distinct mode within a session) so the edit-loop ritual doesn't contaminate normal writing work.

Output is piece-level learning notes plus proposed additions to stream-level `learnings.md` and module-refresh signals. Nothing is appended to stream-level durable artifacts without user approval.

</scope>

<inputs>

Required:
- stream identifier
- original LLM draft (the final LLM-produced version before human editing; for prose artifacts that went through `ghostwriter-copyedit`, this means `edited-draft.md`, not the pre-copyedit raw draft)
- human-approved final; `final.md` must have current sign-off when the formal finalization workflow was used
- existing `learnings.md` for the stream (or confirmation that none exists)
- current piece folder if this is stream work

Useful:
- `style.md`, `audience.md`, `format.md` (helps classify edits and identify module-refresh signals)
- `source-packet.md`, `claim-audit.md` (helps distinguish fact-corrections from preference learnings)
- `content-plan.md`
- editor identity (who made the edits)
- editor notes about intent
- publication status (was the edited final actually published?)
- `qa-report.md` with human sign-off state when available
- existing `piece-learnings.md`
- inline edits from chat
- manually edited Markdown diffs before copyedit

</inputs>

<process>

1. Read both versions in full. Not a line-diff. Reading both versions captures reorderings, restructurings, and tone shifts that diffs miss. For long drafts that don't fit in context with both versions, chunk by section and aggregate at the end.
2. Classify the edit scale: light (typos, minor wording) / moderate (sentence and paragraph changes) / heavy rewrite (substantial restructuring or rewriting).
3. If heavy rewrite: route to `ghostwriter-style` to treat the final as a new style sample; do not run normal ghosteditor flow.
4. For light or moderate: identify differences across word/phrase changes, sentence and paragraph restructuring, section-level changes, tone and register shifts, terminology choices, formatting changes, source handling, audience explanation depth, factual additions, factual corrections, deletions, additions.
5. Classify each candidate:
   - **Likely pattern**: probably reusable; multiple instances or aligns with prior patterns.
   - **Likely context-specific**: probably reflects external context the LLM didn't have (firsthand facts, deadline pressure, comment received post-draft).
   - **Uncertain**: can't confidently classify.
   - **Module-refresh signal**: edit is bigger than one piece; flags that style, audience, format, or sources module needs review.
6. Check each proposed addition against existing `learnings.md`:
   - **Consistent**: reinforces or extends existing learning.
   - **Conflict**: contradicts existing learning. Surface the conflict explicitly: "Existing learnings.md says X. This cycle suggests Y. Deliberate change, refinement, or one-off?"
   - **New territory**: not yet covered.
7. Save useful piece-local observations in `piece-learnings.md` as candidates with source, status, and whether they appear reusable.
8. Present stream-level proposals to user: numbered list, each with what changed, classification, proposed learning text, applies-to category, conflict check, recommended action.
9. User reviews: approve / reject / modify / reclassify / route to module refresh / ignore.
10. Emit approved additions as a markdown chunk for the user to append to `learnings.md`, or update `learnings.md` only after explicit approval.

</process>

<output>

Primary: `piece-learnings.md` updates plus a numbered list of stream-level proposals for user review.

Secondary: a markdown chunk containing approved additions, formatted for direct append to `learnings.md` (production-text artifact inside delimiter).

Module-refresh signals: routing notes for `ghostwriter-style`, `ghostwriter-audience`, `ghostwriter-format`, `ghostwriter-sources` when patterns suggest a brief refresh.

</output>

<learning_quality_threshold>

Append a proposed learning only if:
- reusable across future drafts (not a one-off fact)
- specific (operational, not vague taste)
- not already covered by existing artifacts
- not contradicted by higher-priority artifacts
- not a fact the LLM had no way to know (route to sources, not learnings)
- useful for future drafting (passes the "would this improve next draft" test)

</learning_quality_threshold>

<module_refresh_signals>

- Repeated voice edits → `ghostwriter-style` refresh
- Repeated explanation depth, jargon, or proof-level edits → `ghostwriter-audience` refresh
- Repeated structural edits (intros cut, caveats moved, prose-to-bullets) → `ghostwriter-format` refresh
- Repeated source/caveat/fact corrections → sources or verify process issue
- Repeated AI-pattern cleanup that copyedit should have caught (em dashes, "not just X but Y," watchlist words, structural tells) → `betterwords.md` or `ghostwriter-copyedit.md` gap
- Repeated AI-pattern cleanup that copyedit could not have caught (factual or interpretive habits the draft module produced) → `ghostwriter-draft.md` problem

When a pattern fires, flag it with a refresh recommendation. Do not auto-refresh.

</module_refresh_signals>

<guardrails>

- Do not auto-update `learnings.md` or any other stream-level durable artifact.
- Do not promote piece-local observations directly to stream-level `learnings.md` without approval.
- Do not rewrite the article as the main output.
- Do not generate a new draft unless explicitly asked.
- Do not treat every human edit as a reusable preference.
- Do not learn one-off facts as future rules.
- Do not treat another LLM's edits as user preference unless human-approved. If the edited final was produced by running through a second model, apply extra skepticism to "likely pattern" classifications.
- Do not flatten conflicting editor preferences into a fake average.
- Do not override source truth or verification status with style preferences from edits.
- Do not use the final version as proof that every change was intentional. Some changes may be accidental, mood-driven, or compromise-driven.
- Do not treat an unsigned Final candidate as a human-approved final.
- Do not ignore user inline edits just because they arrived before the formal post-edit cycle.

</guardrails>

<edge_cases>

- **Identical draft and final**: no edits to learn from. Confirm with user, skip cycle, or ask user to point out subtle changes.
- **Heavy rewrite**: too much divergence for line-level learning. Treat final as new style sample; route to `ghostwriter-style`.
- **Multiple editors**: ask whether to weight or annotate by editor; otherwise treat combined edit as single signal.
- **LLM-edited final**: flag the risk (compounding AI tells, copy-editor model's habits surfacing as preferences). Apply extra skepticism.
- **Legal / compliance / source additions in the edit**: route to `ghostwriter-sources` or `ghostwriter-verify`, not style learnings.

</edge_cases>

<visibility_signal>

When existing `learnings.md` crosses ~1,500 words or ~50 entries, surface a one-time note in the session:

"learnings.md for this stream is now ~N words / ~M entries. Consider consolidation: merge redundant entries, remove superseded ones, group themed entries. Consolidation is manual; run Maintenance mode in `ghostwriter` when ready."

Information only. Do not auto-consolidate.

</visibility_signal>

<self_check>

1. Both versions read in full, not just diffed?
2. Edit scale classified before processing?
3. Reusable patterns separated from one-offs?
4. External facts routed to sources, not stored as preferences?
5. Conflicts with existing learnings flagged?
6. Module-refresh signals identified where patterns exceed single pieces?
7. Each proposed learning passes the quality threshold?
8. Output is a proposal for user review, not a silent update?
9. Visibility signal emitted if threshold crossed?
10. Piece-level observations saved to `piece-learnings.md` when a piece folder exists?
11. Inline and manual Markdown edits analyzed alongside final draft/final comparisons?

</self_check>

</module>

