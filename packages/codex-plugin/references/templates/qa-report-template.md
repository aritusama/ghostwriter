<!-- <artifact type="qa-report" state="piece" version="0.1" last_updated="2026-07-28"> -->

Version 0.1. Last updated 2026-07-28. Stable filename: `qa-report-template.md`.

Piece-level final quality gate report. Produced by `ghostwriter-qa`.

<!-- <metadata> -->
<!-- <artifact_type>QA report</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <source_basis required="true">[Candidate draft, workflow recipe, stream artifacts, verification/copyedit reports, external QA if any]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
Piece artifact. Do not convert QA findings into durable stream rules without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Applies to
[Piece folder path, candidate draft file, stream, artifact type, date.]
<!-- </applies_to> -->

<!-- <candidate_draft required="true"> -->
## Candidate draft
[File and version checked, usually `edited-draft.md`, `revised-draft.md`, or `draft.md`.]
<!-- </candidate_draft> -->

<!-- <workflow_recipe required="false"> -->
## Workflow recipe
[Recipe used, or "No workflow recipe used."]
<!-- </workflow_recipe> -->

<!-- <status_inputs required="true"> -->
## Status inputs

| Artifact | Observed status | Notes |
|---|---|---|
| `craft-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| `domain-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| `skeptic-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| `claim-audit.md` | [Verified / Verified with qualifications / Not verified / Not applicable / missing] | |
| `revision-brief.md` | [Ready for one rewrite / Not applicable / missing / blocked] | |
| `copyedit-report.md` | [Copyedited / Copyedited with claim-change warnings / Not applicable / missing] | |
| `metrics.md` | [Current / stale / missing / not applicable] | |

<!-- </status_inputs> -->

<!-- <gate_results required="true"> -->
## Gate results

| Gate | Status | Finding | Route |
|---|---|---|---|
| Editorial audit and one-rewrite contract | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [same frozen draft, independent sessions, consolidated brief, one rewrite] | [none / editorial audit / human decision] |
| Brand context | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Claims policy | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Style, audience, format | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Betterwords | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Verification status | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Copyedit status | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Duplication | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| Metrics | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |
| External QA | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [finding] | [none / module] |

<!-- </gate_results> -->

<!-- <human_signoff required="true"> -->
## Human sign-off

- State: Pending / Approved / Changes requested / Stale
- Candidate file: `[edited-draft.md / revised-draft.md / other]`
- Candidate version or timestamp: `[stable identifier]`
- Candidate SHA-256: `[digest / unavailable]`
- Reviewer identity or role: `[person / role / pending]`
- Decision date: `[YYYY-MM-DD / pending]`
- Review basis: `Exact-candidate line review / Other authorized review / Pending`
- Creator-voice line review completed: `Yes / No / Not applicable / Pending`
- Candidate changed after QA: `No / Yes, affected gates rerun / Yes, sign-off stale`
- Notes: `[explicit approval, requested changes, or reason sign-off is stale]`

Machine QA can mark the candidate Final candidate. `final.md` requires Approved sign-off on this exact candidate.
<!-- </human_signoff> -->

<!-- <external_qa_results required="false"> -->
## External QA results

| Tool | Date | Input | Settings | Result | Interpretation |
|---|---|---|---|---|---|
| [tool] | [date] | [file] | [settings] | [score/report] | [signal, not automatic truth] |

<!-- </external_qa_results> -->

<!-- <blocking_issues required="false" condition="gates failed or blocked"> -->
## Blocking issues

| Issue | Why it blocks final | Required route |
|---|---|---|
| [issue] | [reason] | [module/action] |

<!-- </blocking_issues> -->

<!-- <waivers required="false" condition="user waived a non-truth gate"> -->
## Waivers

| Gate | Waived by | Reason | Risk accepted |
|---|---|---|---|
| [gate] | [person/date] | [reason] | [risk] |

<!-- </waivers> -->

<!-- <qa_decision required="true"> -->
## QA decision
Pass / Pass with qualifications / Fail / Blocked.
<!-- </qa_decision> -->

<!-- <finalization required="true"> -->
## Finalization
[Mark candidate Final candidate / Create `final.md` from the approved exact candidate / Do not create `final.md` / Route back before final.]
<!-- </finalization> -->

<!-- <residual_risks required="false"> -->
## Residual risks
[Known non-blocking risks that remain after QA.]
<!-- </residual_risks> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [By whom]
<!-- </change_log> -->

<!-- </artifact> -->
