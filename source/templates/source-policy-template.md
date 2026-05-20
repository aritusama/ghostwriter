<!-- <artifact type="source-policy" state="stream" version="0.1" last_updated="2026-05-20"> -->

Version 0.1. Last updated 2026-05-20. Stable filename: `source-policy-template.md`.

Optional stream-level artifact. Defines durable source-selection rules for a publication or channel. Does not replace per-piece source packets.

<!-- <metadata> -->
<!-- <artifact_type>Source policy</artifact_type> -->
<!-- <state_level>Stream</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <confidence required="false">High / Medium / Low. Confidence in this policy's fit for the stream.</confidence> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
No durable update without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Applies to
[Stream, publication, product line, or recurring task this policy governs.]
<!-- </applies_to> -->

<!-- <preferred_sources required="true"> -->
## Preferred sources
[Source classes in priority order. Most streams need 3-5 entries; deeper hierarchies are rare.]

1. [Primary / official / original data]
2. [Reputable named-author reporting]
3. [Expert analysis with transparent method]
4. [Limited or "leads only" sources]
<!-- </preferred_sources> -->

<!-- <corpus_relationship required="false" condition="stream has corpus"> -->
## Corpus relationship
[How `corpus/` may be used: style reference only / background archive / source lead list / acceptable primary source archive / never a source by itself.]
<!-- </corpus_relationship> -->

<!-- <sources_to_avoid required="true"> -->
## Sources to avoid
[Content farms, AI summaries without traceable sources, unattributed SEO pages, stale pages, vendor marketing presented as neutral analysis, anonymous social posts as primary evidence.]
<!-- </sources_to_avoid> -->

<!-- <required_support_by_claim_type required="false" condition="claim types have varying evidence requirements"> -->
## Required support by claim type

| Claim type | Required support |
|---|---|
| Numbers / statistics | [requirements] |
| Technical specs | [requirements] |
| Legal / regulatory | [requirements] |
| Product claims | [requirements] |
| Quotes | [requirements] |

<!-- </required_support_by_claim_type> -->

<!-- <recency_rules required="false" condition="stream covers time-sensitive topics"> -->
## Recency rules
[How fresh sources must be by topic type.]
<!-- </recency_rules> -->

<!-- <citation_conventions required="false" condition="stream has visible citations"> -->
## Citation conventions
[Citation style, link placement, attribution format.]
<!-- </citation_conventions> -->

<!-- <known_risks required="false"> -->
## Known risks
[Recurring source risks in this domain or stream.]
<!-- </known_risks> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [Approved by]
<!-- </change_log> -->

<!-- </artifact> -->

