<!-- <artifact type="workflow-recipe" state="stream" version="0.1" last_updated="2026-07-28"> -->

Version 0.1. Last updated 2026-07-28. Stable filename: `workflow-recipe-template.md`.

Stream-level reusable workflow recipe. Built by `ghostwriter-workflow`. Defines how a recurring artifact type should move through Ghostwriter modules and gates.

<!-- <metadata> -->
<!-- <artifact_type>Workflow recipe</artifact_type> -->
<!-- <state_level>Stream</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <confidence required="true">High / Medium / Low. State the reason.</confidence> -->
<!-- <source_basis required="true">[Existing process / successful pieces / user instruction / proposed default]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
No durable update without user approval.
<!-- </update_rule> -->

<!-- <recipe_identity required="true"> -->
## Recipe identity
- Recipe name: `[recipe-name]`
- Artifact type: `[article / post / email / report / release note / script / other]`
- Stream: `[stream-name]`
<!-- </recipe_identity> -->

<!-- <when_to_use required="true"> -->
## When to use
[Trigger, request wording, recurring situation, or campaign event that should select this recipe.]
<!-- </when_to_use> -->

<!-- <required_inputs required="true"> -->
## Required inputs

| Input | Required? | Missing-input fallback |
|---|---|---|
| Current task | Yes | Ask or block |
| Brand context | Yes / No | [fallback] |
| Claims policy | Yes / No | [fallback] |
| Sources | Yes / No / Conditional | [fallback] |
| Style/audience/format briefs | Yes / No / Conditional | [fallback] |
| Human seed | Conditional | Ask or block for creator-voice or personal-perspective work; otherwise not required |

<!-- </required_inputs> -->

<!-- <artifact_sequence required="true"> -->
## Artifact sequence

| Step | Module | Input artifacts | Output artifacts | Blocking rule |
|---:|---|---|---|---|
| 1 | [module] | [inputs] | [outputs] | [rule] |

<!-- </artifact_sequence> -->

<!-- <verification_rules required="true"> -->
## Verification rules
[Not required / Light / Standard / Strict / Conditional. State triggers.]
<!-- </verification_rules> -->

<!-- <editorial_audit_rules required="true"> -->
## Editorial audit rules
[Skip / Conditional / Required. If used, require Craft, Domain, and Skeptic as three separate sibling sessions against one frozen draft; include claim Audit-only verification when factual; consolidate into `revision-brief.md`; perform one full rewrite only.]
<!-- </editorial_audit_rules> -->

<!-- <copyedit_rules required="true"> -->
## Copyedit rules
[Skip / Light / Standard / Heavy / Conditional. State triggers.]
<!-- </copyedit_rules> -->

<!-- <qa_gates required="true"> -->
## QA gates

Every required gate names observable evidence or a review basis. If a required gate has no usable oracle, its fallback is Blocked or human decision.

| Gate | Required? | Pass condition | Evidence or oracle | Failure route |
|---|---|---|---|---|
| Task completion | Yes | Every required atomic acceptance claim from the current task and this recipe passes | [artifact path and content, hash, status, measured output, receipt, command result, or stated review basis] | [owning module / human decision] |
| Editorial audit | Yes / No / Conditional | [required audits share one draft, consolidation ready, one rewrite completed] | [draft identities, audit statuses, revision brief, rewrite record] | `ghostwriter-editorial-audit` / human decision |
| Brand context | Yes / No | [condition] | [candidate evidence plus context reference] | [module] |
| Claims policy | Yes / No | [condition] | [candidate claim plus policy/source reference] | [module] |
| Verification status | Yes / No | [condition] | [claim audit tied to candidate version] | [module] |
| Copyedit status | Yes / No | [condition] | [copyedit report and warning status] | [module] |
| Metrics | Yes / No | [condition] | [measured value and counted scope] | [module] |
| Duplication | Yes / No | [condition] | [comparison result and corpus scope] | [module] |
| External QA | Yes / No | [condition] | [dated report tied to candidate] | [module] |

<!-- </qa_gates> -->

<!-- <storage_rules required="true"> -->
## Storage rules
[Piece folder naming, required files, where final output lives, whether chat-only delivery is allowed.]
<!-- </storage_rules> -->

<!-- <final_status_rules required="true"> -->
## Final status rules
[Conditions for Final candidate / Final / Blocked. Every required task-completion acceptance claim must pass. Machine QA may produce Final candidate only. `final.md` requires explicit human sign-off on the exact candidate. State which machine gates can be waived and which cannot.]
<!-- </final_status_rules> -->

<!-- <human_signoff_rule required="true"> -->
## Human sign-off rule
[Who may approve, how the exact candidate is identified, where approval and its review basis are recorded, and which changes make sign-off stale. For public creator-voice work, require manual line review of the exact candidate.]
<!-- </human_signoff_rule> -->

<!-- <known_failure_modes required="false"> -->
## Known failure modes
[Common errors for this artifact type and where to route them.]
<!-- </known_failure_modes> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [Approved by]
<!-- </change_log> -->

<!-- </artifact> -->
