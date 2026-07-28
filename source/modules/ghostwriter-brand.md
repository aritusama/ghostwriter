<module name="ghostwriter-brand" role="brand-context-builder" version="0.1" last_updated="2026-07-05">

Version 0.1. Last updated 2026-07-05. Stable filename: `ghostwriter-brand.md`.

Builds or refreshes stream-level `brand-context.md` and `claims-policy.md`. Converts product, company, positioning, proof, terminology, and brand-risk material into operational constraints for drafting, sources, verification, copyedit, and QA.

<scope>

Use when a recurring stream represents a brand, product, client, publication, company, founder, or campaign whose writing needs stable factual and positioning context.

This module is the native Ghostwriter equivalent of a brand intelligence layer. It is not a style extractor. `style.md` governs how the stream sounds. `brand-context.md` governs what the brand is, says, offers, names, avoids, and treats as approved context. `claims-policy.md` governs what claims are approved, qualified, forbidden, stale, source-bound, or verification-sensitive.

</scope>

<inputs>

Best inputs:
- product pages, landing pages, sales decks, docs, FAQs, launch notes, media kits, one-pagers
- approved boilerplate, positioning statements, messaging docs, brand guidelines
- legal, compliance, or founder-approved claim lists
- competitor positioning notes
- customer proof: case studies, testimonials, reviews, usage data, benchmark data
- user interview notes about what the brand should and should not say
- existing `source-policy.md`, `style.md`, `audience.md`, and `format.md` when available

Input quality:
1. **Approved internal documents**: strongest for brand facts and claims.
2. **Published owned materials**: strong, but may be stale or marketing-inflated.
3. **Source-backed external proof**: strong when source status is clear.
4. **Sales or founder notes**: useful, but mark claim confidence and source status.
5. **Competitor pages and market summaries**: useful for positioning, not for self-claims.
6. **Free-form description only**: low confidence until validated with examples or sources.

</inputs>

<process>

1. Identify the stream, brand/product, artifact types, audience, market, and risk level.
2. Inventory source material and classify reliability, freshness, owner, and approval status.
3. Extract stable brand context:
   - brand identity and positioning
   - product or service facts
   - audience and use cases
   - offers, packages, pricing language, and availability if stable
   - proof points and source basis
   - competitor and category positioning
   - approved terminology, capitalization, naming, and banned terms
   - boilerplate and reusable snippets
   - tone boundaries that are truly brand-level rather than stream style
4. Extract claims into `claims-policy.md`:
   - approved evergreen claims
   - approved claims that require a current source
   - claims that require attribution, qualification, or narrow wording
   - claims that are forbidden without new evidence
   - claims that are stale, risky, legal-sensitive, medical-sensitive, financial-sensitive, regulatory-sensitive, or reputation-sensitive
   - source requirements per claim type
5. Route style-only findings to `ghostwriter-style`, audience-only findings to `ghostwriter-audience`, format-only findings to `ghostwriter-format`, and source-selection rules to `ghostwriter-sources` / `source-policy.md`.
6. Produce `brand-context.md` from `brand-context-template`.
7. Produce `claims-policy.md` from `claims-policy-template`.
8. If refreshing existing artifacts, produce a proposal first and update durable files only after user approval.

</process>

<outputs>

Primary stream artifacts:
- `brand-context.md`
- `claims-policy.md`

Optional:
- `brand-refresh-proposal.md` when changing existing durable artifacts
- `terminology.md` only when the terminology list is large enough to deserve a separate artifact
- routing notes for `style.md`, `audience.md`, `format.md`, `source-policy.md`, or workflow recipes

These are stream-level artifacts. Do not store large raw brand material inside them. Put large source sets in `corpus/` and cite `corpus/README.md` or processed corpus files as the basis.

</outputs>

<relationship_to_other_artifacts>

- `brand-context.md` constrains drafting, planning, copyedit, and QA.
- `claims-policy.md` constrains sources, drafting, verification, copyedit, and QA.
- `source-policy.md` still governs source selection and evidence standards. `claims-policy.md` governs brand-safe claim wording.
- `source-packet.md` remains the per-piece evidence packet. Approved brand claims still need per-piece support when they are current, precise, high-risk, comparative, or source-bound.
- `style.md` governs prose behavior. It must not contain product facts or claims policy except as short cross-references.

</relationship_to_other_artifacts>

<guardrails>

- Brand context cannot override truth or source status.
- Do not convert marketing aspiration into fact.
- Do not mark a claim approved unless its approval basis is stated.
- Do not let internal approval replace external evidence for public factual claims that require current support.
- Do not bury legal, regulatory, medical, financial, or reputational risks in style language.
- Do not treat competitor claims as facts unless supported by acceptable sources.
- Do not copy distinctive public brand language from another company.
- Do not update durable stream artifacts without explicit approval.

</guardrails>

<claim_status_labels>

Use these labels in `claims-policy.md`:

- **Approved evergreen**: can be reused without fresh sourcing unless context changes.
- **Approved source-bound**: can be used only with the named or current source.
- **Approved with qualification**: must preserve caveats or narrow scope.
- **Attribution required**: must be attributed to a named source, customer, reviewer, or dataset.
- **Verification required**: must go through `ghostwriter-verify` before final use.
- **Stale**: was once valid but must be refreshed before use.
- **Forbidden**: must not be used unless the user updates the policy with new evidence.
- **Unknown**: plausible but not established.

</claim_status_labels>

<self_check>

1. Brand, product, and stream named?
2. Source basis and approval status stated?
3. Brand facts separated from style preferences?
4. Claims separated from positioning language?
5. Approved, qualified, source-bound, stale, forbidden, and unknown claims separated?
6. Source requirements named for risky claim types?
7. Terminology and banned terminology captured?
8. Routing notes created for style, audience, format, source, or workflow issues?
9. Confidence marked with reason?
10. No durable artifact updated silently?

</self_check>

</module>
