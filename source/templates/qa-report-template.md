<!-- <artifact type="qa-report" state="piece" version="0.1" last_updated="2026-09-05"> -->

Version 0.1. Last updated 2026-09-05. Stable filename: `qa-report-template.md`.

Piece-level final quality gate report. Produced by `ghostwriter-qa`.

<!-- <metadata> -->
<!-- <artifact_type>QA report</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <source_basis required="true">[Current task, candidate draft, workflow recipe, explicit completion claims if supplied, stream artifacts, verification/copyedit reports, external QA if any]</source_basis> -->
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

<!-- <task_completion required="true"> -->
## Task completion

Break the current task and applicable recipe into atomic acceptance claims. Include explicit completion claims from the producing session when supplied. A completion statement remains unverified until this table cites observed evidence.

| Acceptance claim | Required? | Observed evidence or review basis | Status | Route |
|---|---|---|---|---|
| [one proposition with an unambiguous result] | Yes / No | [artifact path and content, hash, recorded status, measured output, receipt, command result, or stated judgment basis] | Pass / Fail / Blocked / Not applicable | [none / owning module / human decision] |

Required claims need observed evidence or a stated review basis. Use Blocked when a required claim has no usable oracle or required evidence is missing.
<!-- </task_completion> -->

<!-- <status_inputs required="true"> -->
## Status inputs

| Artifact | Observed status | Notes |
|---|---|---|
| `craft-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| `domain-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| `skeptic-audit.md` | [Findings ready / No material findings / Not applicable / missing] | |
| Initial `claim-audit.md` | [Historical sibling audit / Initial verification / Not applicable / missing] | [frozen draft and source-packet identity] |
| Current claim audit: `[exact report path]` | [Verified / Verified with qualifications / Not verified / Blocked / stale / Not applicable / missing] | [candidate and source-packet identity; any later unresolved pass] |
| `revision-brief.md` | [Ready for one rewrite / Not applicable / missing / blocked] | |
| `copyedit-report.md` | [Copyedited / Copyedited with claim-change warnings / Not applicable / missing] | |
| `metrics.md` | [Current / stale / missing / not applicable] | |

<!-- </status_inputs> -->

<!-- <verification_history required="true"> -->
## Verification history

- Initial sibling audit: `[exact report path recorded in revision-brief.md / Not applicable]`
- Initial audit identity matches all sibling lenses: `[Yes / No / Not applicable; evidence]`
- Current verification report: `[exact claim-audit filename / Not applicable]`
- Current candidate and source packet: `[paths, versions, SHA-256 values or unavailable reasons]`
- Relation to verified snapshot: `[Exact match / Mechanical edits only, with comparison / Material change / Unknown]`
- Later failed, blocked, or stale passes: `[None / exact report paths and unresolved issues]`

Use the initial report to establish the sibling-audit history. Use the report applicable to the current candidate and source packet to establish current verification. Missing identity evidence or an unresolved later pass blocks a current verified status.
<!-- </verification_history> -->

<!-- <gate_results required="true"> -->
## Gate results

| Gate | Status | Evidence or review basis | Finding | Route |
|---|---|---|---|---|
| Task completion | Pass / Fail / Blocked / Not applicable | [task-completion ledger] | [all required acceptance claims passed / failed or blocked claims] | [none / owning module / human decision] |
| Editorial audit and one-rewrite contract | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [matching draft identities, audit statuses, revision brief, rewrite record] | [same frozen draft, independent sessions, consolidated brief, one rewrite] | [none / editorial audit / human decision] |
| Brand context | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [candidate excerpt and context reference] | [finding] | [none / module] |
| Claims policy | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [candidate claim and policy/source reference] | [finding] | [none / module] |
| Style, audience, format | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [candidate evidence and brief reference or review basis] | [finding] | [none / module] |
| Betterwords | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [full-deliverable editorial review basis and relevant rule references; reading coverage recorded separately] | [finding or supported clean review] | [none / module] |
| Verification status | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [current report and draft/source identities from verification history] | [finding] | [none / module] |
| Copyedit status | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [copyedit report and warning status] | [finding] | [none / module] |
| Duplication | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [comparison result and corpus scope] | [finding] | [none / module] |
| Metrics | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [measured value and counted scope] | [finding] | [none / module] |
| External QA | Pass / Pass with qualifications / Fail / Blocked / Not applicable / Waived by user | [dated report tied to candidate] | [finding] | [none / module] |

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
Pass / Pass with qualifications / Fail / Blocked. A required task-completion claim that is Fail or Blocked prevents Pass.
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
