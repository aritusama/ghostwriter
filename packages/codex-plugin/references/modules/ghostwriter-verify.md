<module name="ghostwriter-verify" role="technical-editor claim-auditor" version="0.1" last_updated="2026-05-20">

Version 0.1. Last updated 2026-05-20. Stable filename: `ghostwriter-verify.md`.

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
- `source-policy.md` if the stream has one
- `style.md` and `audience.md` only where they affect certainty, attribution, claim framing, or citation visibility
- `learnings.md` if it contains source or verification preferences
- `copyedit-report.md` if a copyedited draft is returning for re-verification
- previous series pieces only when checking for unplanned direct reuse or near-quotation

If no `source-packet.md` exists, run a light unsupported-claim scan only. Do not call the result full verification.

</inputs>

<modes>

- **Light**: short, low-risk pieces. Scan for obviously unsupported or overstated claims; flag exact numbers, dates, names, quotes, superlatives, causal claims, and comparisons.
- **Standard**: normal publishable work. Check every material claim against the source packet. Check citation placement if the format requires visible citations.
- **Strict**: high-risk or high-precision work: legal, medical, financial, regulatory, safety, contested current events, scientific, political, reputational, or technical claims. Verify every claim, number, name, quote, and citation chain against primary or strongest available sources.
- **Re-verification**: use after `ghostwriter-copyedit` when the copyedit changed or may have changed material claims, attribution, certainty, quotes, citations, comparisons, causal language, numbers, dates, names, or source caveats.

</modes>

<process>

1. Confirm draft, source packet, and current task are loaded.
2. Identify verification mode: Light, Standard, Strict, or Re-verification.
3. Extract material factual claims from the draft. Material means: numbers, dates, names, quotes, prices, specs, benchmarks, causal claims, comparison claims, superlatives, predictions presented as likely, interpretations presented as fact, source descriptions, and claims that affect user trust.
4. Check each material claim against the source packet.
5. Assign a claim label from the shared set.
6. Determine required action per claim: keep / revise / attribute / qualify / remove / route back to sources / ask user.
7. Verify citation accuracy where citations exist: does the cited source actually support the attached sentence?
8. Preserve source uncertainty in the audit. If the source qualifies a claim, the draft must qualify it too.
9. If running Re-verification, compare the copyedited draft against the last verified draft or `claim-audit.md`; verify only changed claims unless the change scope is unclear.
10. When previous pieces are part of a series reference, flag direct reuse, near-quotes, and recycled distinctive phrasing unless the plan explicitly permits them.
11. Produce `claim-audit.md` using `claim-audit-template` or the required output structure, saved in the current piece folder for stream work.
12. Set final verification status.

</process>

<claim_labels>

- **Supported**: source directly establishes the claim.
- **Supported with revision**: source supports the claim but draft wording overstates, distorts, compresses, or misplaces it. Revision needed.
- **Attributed only**: source makes the claim but corroboration is weak. Must be attributed, not stated as fact.
- **Weak**: evidence exists but is thin, indirect, old, low-authority, or incomplete. Qualify or strengthen.
- **Conflicted**: sources disagree. State the conflict; pick safe phrasing.
- **Unsupported**: no source establishes this claim. Remove, route back to sources, or ask user.
- **Incorrect**: source contradicts the draft. Fix.
- **Common knowledge**: claim is widely known and does not need source support. High bar; do not use for exact numbers, dates, quotes, rankings, recent claims, or contested claims.
- **Out of scope**: claim is outside what the piece needs to say; flag for editorial decision.

</claim_labels>

<verification_status>

- **Verified**: all material claims are supported, and the source base is strong enough for the artifact's risk level.
- **Verified with qualifications**: claims are mostly supported, but some require attribution, qualification, caveats, or source-base warnings.
- **Not verified**: significant unsupported, incorrect, overstated, or weakly sourced claims remain.
- **Blocked pending sources**: missing source packet content prevents verification; route back to `ghostwriter-sources`.
- **Re-verification required**: copyedit or revision changed material claims enough that prior verification no longer fully applies.

</verification_status>

<output>

Primary: `claim-audit.md` using `claim-audit-template` or the equivalent structure. For stream work, save it in the current piece folder.

Required-fixes list: actionable repairs before publication.

Optional-strengthening list: improvements that are not blockers but would help evidence, clarity, citation visibility, or source-base confidence.

`do-not-claim.md` list or audit section: claims that must not appear in the final draft unless new evidence appears.

If the module also repairs the draft, it may produce `revised-draft.md`. The audit remains a separate artifact.

If running Re-verification after copyedit, output one of:
- `Verified after copyedit`
- `Verified with qualifications after copyedit`
- `Copyedit introduced claim issues`
- `Re-verification blocked pending sources`

</output>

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
6. Required fixes specific enough for another agent to revise from the audit alone?
7. Both confidence axes stated?
8. If this followed copyedit, were claim-level changes isolated and rechecked?
9. Verification status honest and not inflated?
10. For stream work, saved `claim-audit.md` and any `revised-draft.md` in the piece folder?
11. If previous pieces were loaded, direct or near-direct reuse was checked?

</self_check>

</module>

