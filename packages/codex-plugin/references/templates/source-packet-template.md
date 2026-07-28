<!-- <artifact type="source-packet" state="piece" version="0.1" last_updated="2026-07-05"> -->

Version 0.1. Last updated 2026-07-05. Stable filename: `source-packet-template.md`.

Per-piece evidence package. Turns source material into claim constraints for drafting and verification.

<!-- <metadata> -->
<!-- <artifact_type>Source packet</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <confidence required="true">High / Medium / Low. Source-base confidence: how strong is this packet overall?</confidence> -->
<!-- <source_basis required="true">[User-provided sources / agent research / internal notes / interviews / datasets / docs / recall-only]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
Piece artifact. Update during the session as new sources arrive. Do not convert piece-specific facts into durable stream rules without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Applies to
[Piece title or topic, stream, artifact type, target channel, date.]
<!-- </applies_to> -->

<!-- <piece_storage required="true"> -->
## Piece storage
[Piece folder path, e.g. `streams/[stream]/pieces/0001_short label/`.]
<!-- </piece_storage> -->

<!-- <related_plan required="false" condition="planning applies"> -->
## Related plan
[Path/version of `content-plan.md`. Source packet and plan should be created or updated together when planning is applicable.]
<!-- </related_plan> -->

<!-- <brand_and_claim_policy_references required="false" condition="brand or claims policy applies"> -->
## Brand and claim policy references
[Path/version of `brand-context.md` and `claims-policy.md` used, with any stale or missing policy notes.]
<!-- </brand_and_claim_policy_references> -->

<!-- <corpus_references required="false" condition="stream corpus used"> -->
## Corpus references

| Corpus file or index | Role in this packet | Notes |
|---|---|---|
| [path] | Background / sample evidence / index lookup / exclusion check | |

<!-- </corpus_references> -->

<!-- <source_inventory required="true"> -->
## Source inventory

| Source | Type | Date | Credibility | Relevance | Notes |
|---|---|---:|---|---|---|
| [source] | Primary / secondary / commentary / anecdotal / AI-generated / unknown | [date] | High / Medium / Low | Central / supporting / background / weak | |

<!-- </source_inventory> -->

<!-- <supported_facts required="true"> -->
## Supported facts
Facts the draft may claim directly, with source references.

- [Fact]
  - Support: [source / section / quote / data]
<!-- </supported_facts> -->

<!-- <weak_or_attributed_claims required="false" condition="weak claims exist"> -->
## Weak or attributed claims
Claims that may be used only with attribution or qualification.

- [Claim]
  - Support: [source]
  - Drafting rule: attribute / qualify / avoid confident phrasing
<!-- </weak_or_attributed_claims> -->

<!-- <claims_policy_mapping required="false" condition="claims policy applies"> -->
## Claims policy mapping

| Policy claim | Policy status | Evidence in this packet | Drafting rule |
|---|---|---|---|
| [claim] | Approved evergreen / Approved source-bound / Approved with qualification / Attribution required / Verification required / Stale / Forbidden / Unknown | [source or gap] | [claim / qualify / attribute / avoid / block] |

<!-- </claims_policy_mapping> -->

<!-- <conflicting_evidence required="false" condition="conflicts exist"> -->
## Conflicting evidence
Where sources disagree and how the draft should handle it.

- Conflict: [description]
  - Stronger source: [source]
  - Safe phrasing: [drafting constraint]
<!-- </conflicting_evidence> -->

<!-- <exact_details required="true"> -->
## Exact details
High-risk details that must be preserved exactly: numbers, dates, names, quotes, prices, specs.

| Detail | Value | Source | Notes |
|---|---|---|---|
| [detail] | [value] | [source] | |

<!-- </exact_details> -->

<!-- <definitions_and_background required="false" condition="piece needs explanatory context"> -->
## Definitions and background
Terms, context, baseline explanation needed for the piece.
<!-- </definitions_and_background> -->

<!-- <useful_examples required="false"> -->
## Useful examples
Concrete examples the draft can use.
<!-- </useful_examples> -->

<!-- <source_gaps required="false" condition="gaps exist"> -->
## Source gaps
Missing evidence, unavailable primary sources, stale sources, claims needing verification or further research.
<!-- </source_gaps> -->

<!-- <drafting_rules required="true"> -->
## Drafting rules
What the writer may claim, must qualify, must attribute, must avoid.

- May claim: [list]
- Must attribute: [list]
- Must qualify: [list]
- Must avoid: [list]
<!-- </drafting_rules> -->

<!-- <verification_targets required="false" condition="verification will run"> -->
## Verification targets
Claims that `ghostwriter-verify` must check against sources.

- [Claim]
- [Claim]
<!-- </verification_targets> -->

<!-- <do_not_claim required="false" condition="forbidden claims exist"> -->
## Do not claim
Claims that must not appear in the draft unless new evidence appears.

- [Claim]
<!-- </do_not_claim> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [By whom]
<!-- </change_log> -->

<!-- </artifact> -->

