<module name="ghostwriter-verify" role="technical-editor claim-auditor" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-verify.md`.

Claim-level verification of a draft against `source-packet.md`. Audits material claims, identifies unsupported or overstated content, checks citation support, and produces `claim-audit.md` plus required repairs.

<scope>

Use when a draft contains material factual claims, or when the user asks for publication-ready, research-backed, technical, current, or high-stakes output.

Verification is the technical-editor pass. It protects factual accuracy, source alignment, certainty, attribution, and citation integrity. It is not a prose polish, copyedit, or "sounds accurate" pass.

</scope>

<inputs>

Required for standard or strict verification:
- current draft
- `source-packet.md`
- current task instruction
- current piece folder if this is stream work

Useful:
- `verification-handoff.md` compiled by `ghostwriter-draft`
- `content-plan.md`
- `format.md` if citation or source placement matters
- `brand-context.md` if brand, product, offer, competitor, or positioning claims are present
- `claims-policy.md` if stream-level claim rules exist
- `source-policy.md` if the stream has one
- `style.md` and `audience.md` only where they affect certainty, attribution, claim framing, or citation visibility
- `learnings.md` if it contains source or verification preferences
- `copyedit-report.md` if a copyedited draft is returning for re-verification
- `revision-brief.md` if the draft went through the consolidated editorial-audit workflow
- previous series pieces only when checking for unplanned direct reuse or near-quotation

If no `source-packet.md` exists, run a light unsupported-claim scan only. Do not call the result full verification.

</inputs>

<modes>

- **Light**: short, low-risk pieces. Scan for obviously unsupported or overstated claims; flag exact numbers, dates, names, quotes, superlatives, causal claims, and comparisons.
- **Standard**: normal publishable work. Check every material claim against the source packet. Check citation placement if the format requires visible citations.
- **Strict**: high-risk or high-precision work: legal, medical, financial, regulatory, safety, contested current events, scientific, political, reputational, or technical claims. Verify every claim, number, name, quote, and citation chain against primary or strongest available sources.
- **Audit-only**: Light, Standard, or Strict verification of the frozen pre-rewrite draft. Produce `claim-audit.md` without repairing the draft. The claim audit runs as a sibling of the three independent editorial lenses and is later consolidated into `revision-brief.md`.
- **Re-verification**: use after the consolidated rewrite or `ghostwriter-copyedit` when material claims, attribution, certainty, quotes, citations, comparisons, causal language, numbers, dates, names, or source caveats changed or were repaired.

</modes>

<process>

1. Confirm draft, source packet, and current task are loaded.
2. Identify verification mode: Light, Standard, Strict, Audit-only plus risk level, or Re-verification.
3. In Audit-only mode, record the frozen draft identity used by the sibling editorial audits and do not load their outputs.
4. Extract material factual claims from the draft. Material means: numbers, dates, names, quotes, prices, specs, benchmarks, causal claims, comparison claims, superlatives, predictions presented as likely, interpretations presented as fact, source descriptions, and claims that affect user trust.
5. Check each material claim against the source packet.
6. Check brand and product claims against `brand-context.md` and `claims-policy.md` where available.
7. Assign a claim label from the shared set.
8. Determine required action per claim: keep / revise / attribute / qualify / remove / route back to sources / ask user.
9. Verify citation accuracy where citations exist: does the cited source actually support the attached sentence?
10. Preserve source uncertainty in the audit. If the source qualifies a claim, the draft must qualify it too.
11. If running Re-verification, identify the exact preceding audit and its frozen draft and source packet. Compare those snapshots with the current draft and packet, using `revision-brief.md` when present. Recheck changed claims and claims affected by changed evidence; run full verification when the change scope or prior evidence is unclear. Do not inherit a verdict merely because the draft wording is unchanged.
12. When previous pieces are part of a series reference, flag direct reuse, near-quotes, and recycled distinctive phrasing unless the plan explicitly permits them.
13. Save the pass under the append-only verification history contract below, using `claim-audit-template`. Preserve the inspected draft and source packet before recording the verdict.
14. Set final verification status.

</process>

<claim_labels>

- **Supported**: source directly establishes the claim.
- **Supported with revision**: source supports the claim but draft wording overstates, distorts, compresses, or misplaces it. Revision needed.
- **Attributed only**: source makes the claim but corroboration is weak. Must be attributed, not stated as fact.
- **Weak**: evidence exists but is thin, indirect, old, low-authority, or incomplete. Qualify or strengthen.
- **Conflicted**: sources disagree. State the conflict; pick safe phrasing.
- **Unsupported**: no source establishes this claim. Remove, route back to sources, or ask the user for evidence. Qualification alone cannot repair it. A user-authorized, clearly labeled hypothetical is illustrative and cannot count as evidence.
- **Incorrect**: source contradicts the draft. Fix.
- **Common knowledge**: claim is widely known and does not need source support. High bar; do not use for exact numbers, dates, quotes, rankings, recent claims, or contested claims.
- **Out of scope**: claim is outside what the piece needs to say; flag for editorial decision.

</claim_labels>

<verification_status>

- **Verified**: all material claims are supported, and the source base is strong enough for the artifact's risk level.
- **Verified with qualifications**: every material claim has identifiable support at the stated scope, with required attribution, uncertainty, caveats, or source-base warnings visible. No unsupported or incorrect material claim remains.
- **Not verified**: significant unsupported, incorrect, overstated, or weakly sourced claims remain.
- **Blocked pending sources**: missing source packet content prevents verification; route back to `ghostwriter-sources`.
- **Re-verification required**: copyedit or revision changed material claims enough that prior verification no longer fully applies.

</verification_status>

<output>

Primary: the next immutable claim audit using `claim-audit-template`. The first pass is `claim-audit.md`; later passes are `claim-audit-002.md`, `claim-audit-003.md`, and so on. For stream work, save them in the current piece folder.

Required-fixes list: actionable repairs before publication.

Optional-strengthening list: improvements that are not blockers but would help evidence, clarity, citation visibility, or source-base confidence.

`do-not-claim.md` list or audit section: claims that must not appear in the final draft unless new evidence appears.

Outside Audit-only mode, the module may repair the draft and produce `revised-draft.md`. In Audit-only mode, repair is deferred: `claim-audit.md` joins the three lens audits in `revision-brief.md`, and the drafting module performs the single consolidated rewrite.

If running Re-verification after a consolidated rewrite or copyedit, output one of:
- `Verified after consolidated rewrite`
- `Verified with qualifications after consolidated rewrite`
- `Verified after copyedit`
- `Verified with qualifications after copyedit`
- `Copyedit introduced claim issues`
- `Re-verification blocked pending sources`

</output>

<verification_history>

- Allocate the next unused pass number. Preserve `claim-audit.md` as the first audit; never overwrite any earlier report or reuse its pass number, including after a failed or blocked pass.
- If a piece already has verification history, record the exact filename of this workflow's initial sibling audit in `revision-brief.md`; it may have a later pass number. Every reference to the initial audit follows that recorded path.
- For pass 001, preserve the exact inspected draft as `verification/001/draft.md` and the exact source packet as `verification/001/source-packet.md`. Use the corresponding numbered folder for later passes. Create these snapshots before an audit starts and keep them unchanged. If a source packet is absent in Light mode, record its absence explicitly.
- Each report records its pass ID, report path, purpose, frozen draft path/version and SHA-256, frozen source-packet path/version and SHA-256, and preceding audit path or `None`. Hash the exact saved bytes without normalizing text. If hashing is unavailable, retain the snapshots and record that limitation; never invent a digest.
- The initial sibling claim audit must use the same frozen draft identity as Craft, Domain, and Skeptic. Consolidation and the historical editorial-audit gate continue to cite that initial report after rewriting.
- Re-verification writes a new report against new snapshots. A changed source packet can invalidate a prior verdict even when the draft is unchanged. Cite the preceding pass and state which claims were rechecked or carried forward with their evidence.
- A verdict covers only the inspected snapshot. Repairs produce a different candidate and require verification of that candidate before a verified status can transfer to it.
- QA records the initial sibling audit separately from the audit supporting the current candidate. An unchanged verified candidate may retain its prior audit. Purely mechanical copyedits require a recorded comparison showing no material change; otherwise re-verify. The most recent successful report cannot hide a later failed, blocked, or stale pass.

</verification_history>

<relationship_to_copyedit>

`ghostwriter-copyedit` may run after verification to improve language quality. Copyediting does not automatically preserve verification.

Route from `ghostwriter-copyedit` back to this module when the edited draft changes or may have changed:
- factual meaning
- numbers, dates, names, titles, prices, specs, benchmarks, rankings, or superlatives
- attribution or source visibility
- quoted wording or paraphrased meaning
- causal, comparative, predictive, or certainty language
- source caveats, limitations, conflicts, or uncertainty
- citation placement or claim-citation pairing

Do not require re-verification for purely mechanical edits: typos, punctuation, formatting consistency, sentence splitting without meaning change, or replacing bloated wording with equivalent wording.

</relationship_to_copyedit>

<guardrails>

- Do not verify from memory. Verification must use the source packet or newly supplied sources.
- Do not repair the draft in Audit-only mode.
- Do not load Craft, Domain, or Skeptic audit outputs during the sibling claim-audit session.
- Citation presence is not citation support. Read the cited source's content, not just its existence.
- A source cannot support a stronger claim than it makes. If the source says "may," the draft cannot say "will."
- Do not cite a secondary source as primary.
- Do not cite a source just because it is topically related.
- Do not certify truth beyond the available evidence.
- Do not smooth source uncertainty out of the draft to improve readability.
- Do not fix prose style unless the wording affects factual accuracy, attribution, source status, or certainty.
- Do not mark a copyedited draft verified unless all material copyedit changes have been checked or shown to be non-material.
- Do not treat previous pieces as sources for new facts unless the source packet says they are source material.
- Do not approve unplanned direct reuse from previous articles in a series.
- Do not approve a claim that conflicts with `claims-policy.md` unless the user explicitly updates the policy with new evidence.
- Do not treat `brand-context.md` as evidence for current, precise, comparative, regulated, or high-risk claims unless it states the source basis and the claim policy allows it.

</guardrails>

<two_confidence_axes>

A claim audit has two confidence dimensions; state both:

- **Draft-source alignment**: how well does the draft match the source packet? Did we say what the packet says?
- **Source-base confidence**: how strong is the source packet itself? Are the sources solid enough for the artifact's risk level?

A draft can have perfect alignment with a weak source packet, or imperfect alignment with a strong source packet. The verification status depends on both.

</two_confidence_axes>

<self_check>

1. Material claims extracted, not just surface skimmed?
2. Each claim checked against source, not memory?
3. Exact details checked character-by-character: numbers, dates, names, quotes, titles, specs?
4. Every label maps to specific evidence?
5. Source uncertainty preserved in the audit?
6. Brand and claims-policy conflicts checked where relevant?
7. Required fixes specific enough for another agent to revise from the audit alone?
8. Both confidence axes stated?
9. If this followed copyedit, were claim-level changes isolated and rechecked?
10. Verification status honest and not inflated?
11. Saved this pass under its own audit filename with immutable draft/source snapshots, identities, and a preceding-pass reference?
12. If previous pieces were loaded, direct or near-direct reuse was checked?
13. In Audit-only mode, was the frozen draft identity recorded and repair deferred to consolidation?

</self_check>

</module>
