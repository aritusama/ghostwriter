<!-- <artifact type="claim-audit" state="piece" version="0.1" last_updated="2026-09-05"> -->

Version 0.1. Last updated 2026-09-05. Stable filename: `claim-audit-template.md`.

Output of `ghostwriter-verify`. Audits material claims in a draft against the source packet.

<!-- <metadata> -->
<!-- <artifact_type>Claim audit</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <confidence_axes required="true"> -->
## Confidence axes

**Draft-source alignment**: High / Medium / Low. How well did the draft match the packet?

**Source-base confidence**: High / Medium / Low. Was the packet itself strong enough?

<!-- </confidence_axes> -->
<!-- <source_basis required="true">[Draft version, source packet version, verification handoff version, additional sources used.]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
Append-only piece evidence. Use `claim-audit.md` for pass 001 and `claim-audit-NNN.md` for later passes. Never overwrite an earlier report or its snapshots. Do not treat audit conclusions as durable stream rules without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Applies to
[Frozen draft file/version, SHA-256 when available, source packet version, date.]
<!-- </applies_to> -->

<!-- <audit_identity required="true"> -->
## Audit identity

- Pass ID: `[001 / 002 / ...; next unused number]`
- Report path: `[claim-audit.md / claim-audit-NNN.md]`
- Purpose: `[Initial sibling audit / Initial verification / Post-rewrite / Post-copyedit / Source update]`
- Frozen draft: `[verification/NNN/draft.md]`
- Draft version and SHA-256: `[version; digest or explicit unavailable reason]`
- Frozen source packet: `[verification/NNN/source-packet.md / Absent in Light mode]`
- Source-packet version and SHA-256: `[version; digest or explicit unavailable reason]`
- Preceding audit: `[exact report path / None]`

The verdict covers these snapshots. Hash their exact saved bytes without normalization. Record changed evidence as well as changed wording when deciding what to recheck.
<!-- </audit_identity> -->

<!-- <piece_storage required="true"> -->
## Piece storage
[Piece folder path.]
<!-- </piece_storage> -->

<!-- <verification_mode required="true"> -->
## Verification mode
Light / Standard / Strict / Audit-only plus risk level / Re-verification, with reason.
<!-- </verification_mode> -->

<!-- <summary required="true"> -->
## Summary

- Supported claims: [count]
- Claims needing revision: [count]
- Attributed-only claims: [count]
- Weak claims: [count]
- Conflicted claims: [count]
- Unsupported claims: [count]
- Incorrect claims: [count]
- Final status: [Verified / Verified with qualifications / Not verified / Blocked pending sources]

<!-- </summary> -->

<!-- <claim_table required="true"> -->
## Claim table

| Claim | Type | Status | Source support | Required action |
|---|---|---|---|---|
| [claim] | Factual / number / date / quote / causal / comparison / prediction / interpretation | Supported / supported with revision / attributed only / weak / conflicted / unsupported / incorrect / common knowledge / out of scope | [source / packet section] | Keep / revise / attribute / qualify / remove / route to sources / ask user |

<!-- </claim_table> -->

<!-- <brand_and_claim_policy_findings required="false" condition="brand context or claims policy applies"> -->
## Brand and claim policy findings

| Draft claim or term | Policy/context reference | Finding | Required action |
|---|---|---|---|
| [claim or term] | `brand-context.md` / `claims-policy.md` | Matches / needs qualification / source-bound / stale / forbidden / unknown / terminology issue | Keep / revise / remove / route to brand / route to sources |

<!-- </brand_and_claim_policy_findings> -->

<!-- <required_fixes_before_publishing required="true"> -->
## Required fixes before publishing
[Specific repairs needed before delivery. Actionable, not commentary.]
<!-- </required_fixes_before_publishing> -->

<!-- <consolidation_route required="false" condition="independent editorial-audit workflow applies"> -->
## Consolidation route
[In Audit-only mode, state that required fixes must be carried into `revision-brief.md` and that no repair was performed in this session.]
<!-- </consolidation_route> -->

<!-- <optional_strengthening_fixes required="false"> -->
## Optional strengthening fixes
[Improvements that would improve evidence, clarity, or source visibility but are not blockers.]
<!-- </optional_strengthening_fixes> -->

<!-- <do_not_claim_list required="false" condition="forbidden claims surfaced"> -->
## Do not claim list
[Claims that must not appear in the final draft unless new evidence appears.]
<!-- </do_not_claim_list> -->

<!-- <open_verification_gaps required="false" condition="missing sources or unresolved checks"> -->
## Open verification gaps
[Missing sources or facts requiring user / source follow-up.]
<!-- </open_verification_gaps> -->

<!-- <final_verification_status required="true"> -->
## Final verification status
Verified / Verified with qualifications / Not verified / Blocked pending sources / Re-verification required / Verified after consolidated rewrite / Verified after copyedit / Copyedit introduced claim issues.
<!-- </final_verification_status> -->

<!-- <verification_cycle required="false" condition="multiple audits exist for this piece"> -->
## Verification cycle
Initial / Audit-only sibling pass / Re-verification after consolidated rewrite / Re-verification after copyedit / Final re-verification.
<!-- </verification_cycle> -->

<!-- <series_reuse_check required="false" condition="previous pieces were used as context"> -->
## Series reuse check
[Direct reuse / near-quote / repeated distinctive phrasing findings. Previous pieces are continuity context unless explicit quoting was approved.]
<!-- </series_reuse_check> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [By whom]
<!-- </change_log> -->

<!-- </artifact> -->
