<!-- <artifact type="copyedit-report" state="piece" version="0.1" last_updated="2026-07-17"> -->

Version 0.1. Last updated 2026-07-17. Stable filename: `copyedit-report-template.md`.

Output of `ghostwriter-copyedit`. Captures the editorial decisions, claim-change warnings (if any), and the copyedit status for the piece. The edited draft itself lives in `edited-draft.md`; this report is the accompanying audit.

<!-- <metadata> -->
<!-- <artifact_type>Copyedit report</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <source_basis required="true">[Input draft version, verification status observed, copyedit mode used, style/audience/format briefs applied.]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
Piece artifact. Do not convert copyedit decisions into durable stream rules without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Applies to
[Input draft version, source packet version if relevant, stream, artifact type, date.]
<!-- </applies_to> -->

<!-- <piece_storage required="true"> -->
## Piece storage
[Piece folder path. `edited-draft.md`, `copyedit-report.md`, `piece-learnings.md`, and `metrics.md` should live here for stream work.]
<!-- </piece_storage> -->

<!-- <input_draft_reference required="true"> -->
## Input draft reference
[Paste reference to the input draft, link, or version identifier. Typically `draft.md` or `revised-draft.md`.]
<!-- </input_draft_reference> -->

<!-- <revision_brief_reference required="false" condition="input is consolidated rewrite"> -->
## Revision brief reference
[Path/version of `revision-brief.md`. Copyedit must be Light and must not start a second structural rewrite.]
<!-- </revision_brief_reference> -->

<!-- <verification_status_observed required="true"> -->
## Verification status observed
[The verification status of the input draft. One of: Verified / Verified with qualifications / Not verified / Blocked pending sources / Not required.]
<!-- </verification_status_observed> -->

<!-- <copyedit_mode_used required="true"> -->
## Copyedit mode used
Light / Standard / Heavy. Use Light after a consolidated audit-guided rewrite.
<!-- </copyedit_mode_used> -->

<!-- <blocking_issues required="false" condition="issues prevent final use"> -->
## Blocking issues
[Issues that prevent the artifact from being used as final. Each issue states what blocks the edit and what the user needs to decide.]
<!-- </blocking_issues> -->

<!-- <claim_change_warnings required="false" condition="copyedit may have changed material claims"> -->
## Claim change warnings
[Changes that may have altered factual meaning, attribution, certainty, citations, numbers, dates, names, quotes, or comparisons. Each warning routes back to `ghostwriter-verify` in Re-verification mode.]

| Location | Change | Risk type | Recommended action |
|---|---|---|---|
| [section / paragraph / line] | [what changed] | [factual / attribution / certainty / quote / number / date / name / comparison / causal] | [re-verify / accept / discuss] |

<!-- </claim_change_warnings> -->

<!-- <style_and_structure_issues required="false"> -->
## Style and structure issues
[Meaningful editorial decisions: AI-like phrasing removed, structural tells addressed, register adjustments, format alignment. Not a changelog of commas; only material decisions.]
<!-- </style_and_structure_issues> -->

<!-- <brand_and_claim_policy_issues required="false" condition="brand context or claims policy affected copyedit"> -->
## Brand and claim policy issues
[Terminology, positioning, approved claim wording, required qualifications, or do-not-say items that affected the edit.]
<!-- </brand_and_claim_policy_issues> -->

<!-- <edit_strategy required="true"> -->
## Edit strategy
[One short paragraph: what changed at the section / paragraph / sentence level, and why. Anchored in the input draft's specific failures, not generic copyedit description.]
<!-- </edit_strategy> -->

<!-- <edited_draft_reference required="true"> -->
## Edited draft reference
[Pointer to `edited-draft.md` or, for short artifacts, the edited draft inline.]
<!-- </edited_draft_reference> -->

<!-- <piece_learning_candidates required="false"> -->
## Piece learning candidates
[Material edit patterns to add to `piece-learnings.md`; do not promote directly to stream-level `learnings.md` without approval.]
<!-- </piece_learning_candidates> -->

<!-- <metrics_update required="false" condition="length target exists"> -->
## Metrics update
[Path/status of `metrics.md` update. Counts must be measured, not estimated.]
<!-- </metrics_update> -->

<!-- <residual_risks required="false" condition="known unresolved risks remain"> -->
## Residual risks
[Risks the copyedit could not address: missing context, verification still required, protected wording not checked, source-base concerns, or structural problems that would require a human decision before any second rewrite.]
<!-- </residual_risks> -->

<!-- <copyedit_status required="true"> -->
## Copyedit status
Copyedited / Copyedited, verification still required / Copyedited with claim-change warnings / Blocked pending verification / Blocked pending instruction.
<!-- </copyedit_status> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [By whom]
<!-- </change_log> -->

<!-- </artifact> -->

