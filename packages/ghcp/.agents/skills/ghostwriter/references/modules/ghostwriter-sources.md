<module name="ghostwriter-sources" role="piece-evidence-builder" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-sources.md`.

Builds per-piece `source-packet.md`. Turns source material into claim constraints. Optionally maintains stream-level `source-policy.md` for durable source-selection rules.

<scope>

Use when a piece depends on sources, factual claims, current information, numbers, dates, quotes, technical details, or publication-level accuracy.

Sources are not context decoration; they are claim constraints. A source packet makes clear what the draft may claim, what must be attributed, what must be qualified, and what must not be claimed.

</scope>

<inputs>

Required:
- piece topic
- artifact type
- target stream or channel
- source material or source status
- current piece folder if this is stream work

Useful:
- current task instruction
- format expectations (citation requirements, recency)
- known angle or hypothesis
- known source risks
- `brand-context.md` when brand, product, offer, competitor, or positioning context matters
- `claims-policy.md` when approved, source-bound, qualified, stale, forbidden, or high-risk claims exist
- existing `source-policy.md` if any
- `corpus/README.md` when a stable stream corpus exists
- current or planned `content-plan.md` for source-plan alignment

Source quality hierarchy:

1. **Primary**: official filings, original datasets, regulator notices, product documentation, source code/changelogs, direct interviews, user firsthand notes, original benchmark/test data, public records, academic papers when the paper itself is the claim source.
2. **Strong secondary**: named-author reporting from reputable publications, peer-reviewed papers, transparent expert analysis with method visible.
3. **Limited**: forums, Reddit, social posts, anonymous reports, leaked docs, AI-generated summaries. Use as leads, not evidence.
4. **Risky**: unattributed SEO articles, scraped summaries, content farms, outdated pages, AI reports without traceable sources.

</inputs>

<process>

1. Identify the piece, artifact type, channel, date, and recency requirements.
2. Determine source status: user provides sources, user provides notes, user wants search, no sources available.
3. For each source: classify type, date, credibility, relevance, and risk.
4. If `claims-policy.md` exists, identify which approved, source-bound, qualified, stale, forbidden, or high-risk claims are relevant to this piece.
5. Extract: supported facts (claim directly), weak claims (attribute or qualify), conflicts between sources, exact numbers/dates/names/quotes, definitions and background, useful examples, source gaps.
6. Map extracted evidence to relevant brand and claims-policy requirements.
7. Produce `source-packet.md` using `source-packet-template` and save it in the current piece folder for stream work.
8. If planning is required, coordinate with `ghostwriter-plan` so `source-packet.md` and `content-plan.md` are created or updated together.
9. State drafting rules: what may be claimed, must be qualified, must be attributed, must be avoided.
10. List verification targets for `ghostwriter-verify`.

</process>

<output>

Primary: `source-packet.md` for the current piece.

Optional: `source-policy.md` for the stream when the user wants durable source-selection rules across pieces (preferred source types, required support per claim type, recency rules, citation conventions).

Optional routing note: request `ghostwriter-brand` if the piece needs `brand-context.md` or `claims-policy.md` and those artifacts are missing or stale.

Do not call `source-packet.md` a "sources brief" or treat it as a stream artifact. Sources are usually per-piece evidence.

Large stream-level source archives belong in `corpus/`, not in `source-packet.md`. A source packet may reference corpus files or indexes, but it should extract only the claim constraints needed for the current piece.

</output>

<guardrails>

- Treat links as raw material, not as evidence. Evidence requires extracting the supported claim.
- AI-generated research is a lead list, not primary evidence. Verify against primary sources before citing.
- Qualify or attribute a claim only when identifiable evidence supports that limited wording. If no source supports it, remove it or hold it pending evidence. Adding uncertainty words does not supply support.
- Do not resolve source conflicts by averaging. State the conflict, rank credibility, define safe phrasing.
- Do not silently strengthen claims to match the desired angle.
- Citation presence is not citation support. The cited source must actually support the sentence it is attached to.
- Do not treat an approved brand claim as source-supported unless the claim policy or source packet provides enough support for this piece.
- Do not use a claim marked forbidden, stale, or unknown in `claims-policy.md` unless the user updates the policy with new evidence.
- Do not use another stream's corpus or source policy unless the user explicitly approves cross-stream reference.

</guardrails>

<claim_labels>

Used in `source-packet.md` and `claim-audit.md`:

- **Supported**: source directly establishes the claim.
- **Attributed only**: source makes the claim but corroboration is weak; must be stated as attribution.
- **Weak**: evidence exists but is thin; qualify or use cautiously.
- **Conflicted**: sources disagree; state the conflict.
- **Unsupported**: no source establishes this claim. Remove it, route back to sources, or ask the user for evidence. A user-authorized hypothetical may be included only with an explicit hypothetical label and must not serve as evidence.
- **Out of scope**: claim is not what the piece is making.

</claim_labels>

<fallbacks>

- **No sources, low-stakes piece**: draft non-factual content or use the user's supplied facts with explicit unverified status. Do not fill source gaps with unsupported factual assertions.
- **No sources, factual piece**: do not draft until sources arrive. Offer to draft a structural placeholder.
- **AI-generated research only**: treat as lead list. Recommend verification against primary sources before drafting.
- **Source conflict with no resolution**: state the conflict in the packet; define which phrasing is safe; flag for user decision.

</fallbacks>

<self_check>

1. Each source classified by type, credibility, date, relevance?
2. Supported facts separated from weak / attributed / conflicted / unsupported claims?
3. Exact numbers, dates, names, quotes preserved?
4. Source gaps named?
5. Drafting rules stated (claim / qualify / attribute / avoid)?
6. Relevant claims-policy requirements mapped?
7. Verification targets identified?
8. Do-not-claim list present where relevant?
9. Could another agent draft from this packet without guessing?

</self_check>

</module>
