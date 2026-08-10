<module name="ghostwriter-workflow" role="workflow-recipe-builder" version="0.1" last_updated="2026-07-28">

Version 0.1. Last updated 2026-07-28. Stable filename: `ghostwriter-workflow.md`.

Builds and applies reusable stream-level workflow recipes. A workflow recipe defines the required inputs, artifact sequence, module routing, quality gates and their evidence oracles, storage rules, and final status rules for a recurring artifact type.

<scope>

Use when a stream repeatedly produces the same kind of artifact: articles, LinkedIn posts, product emails, newsletters, release notes, case studies, reports, scripts, slide text, or campaign assets.

Workflow recipes are the native Ghostwriter equivalent of repeatable Jasper/Copy.ai-style content workflows. They do not generate text directly. They tell the orchestrator which modules and artifacts must run, in what order, and what blocks final delivery.

</scope>

<inputs>

Required:
- stream name
- artifact type
- recurring goal
- required inputs
- expected output files
- default module sequence
- verification and copyedit requirements
- independent editorial-audit and consolidation requirements
- final QA requirements
- task-completion acceptance claims and evidence oracles
- human sign-off requirement for `final.md`
- human-contribution rule for creator-voice or personal-perspective artifacts

Useful:
- `stream-manifest.md`
- `brand-context.md`
- `claims-policy.md`
- `style.md`
- `audience.md`
- `format.md`
- `source-policy.md`
- examples of previous successful pieces
- failure patterns from `piece-learnings.md`, `learnings.md`, lens audits, `revision-brief.md`, `claim-audit.md`, `copyedit-report.md`, or `qa-report.md`

</inputs>

<process>

1. Identify the recurring artifact type and where it lives in the stream.
2. Define the workflow trigger: user request, schedule, campaign event, product release, research packet, or manual run.
3. Define required inputs and what happens when each input is missing. For creator-voice or personal-perspective artifacts, require a human-supplied angle, notes, rough draft, firsthand observation, or explicit stance; otherwise mark the human seed not required.
4. Define the module sequence using Ghostwriter modules. For audit-heavy prose, use: brand check -> sources -> plan -> draft -> independent claim/Craft/Domain/Skeptic audits -> consolidate -> one rewrite -> re-verify -> Light copyedit -> QA -> Final candidate -> human sign-off -> final.
5. Define artifact storage paths under the stream and piece folder.
6. Define verification rules:
   - verification not required
   - light verification
   - standard verification
   - strict verification
   - re-verification after copyedit
7. Define editorial-audit rules:
   - skip / conditional / required
   - three separate sibling sessions against one frozen draft
   - claim audit included in the same audit batch when factual
   - consolidation into `revision-brief.md`
   - one full rewrite only
8. Define copyedit rules:
   - skip
   - light
   - standard
   - heavy
   - Light only after a consolidated audit-guided rewrite
9. Define QA gates:
   - task completion against the current task and recipe
   - brand context check
   - claims-policy check
   - style/audience/format check
   - betterwords check
   - duplication check
   - metrics check
   - external QA check, if configured
10. For every required QA gate, define the observable evidence or review basis that can pass it. If no usable oracle exists, define a Blocked or human-decision fallback.
11. Define final status rules and blockers. Passing machine QA yields Final candidate; `final.md` requires explicit human sign-off on the exact candidate. For public creator-voice work, approval follows a manual line review and records that review basis.
12. Produce `workflows/[recipe-name].md` from `workflow-recipe-template`.
13. If adding or changing a stream recipe, update `stream-manifest.md` only after user approval.

</process>

<outputs>

Primary:
- `workflows/[recipe-name].md`

Optional:
- `workflow-refresh-proposal.md` when changing existing recipes
- routing notes for missing stream artifacts

Workflow recipes are stream-level durable artifacts. Do not silently change them based on one piece unless the user approves the change as durable.

</outputs>

<default_recipe_types>

Recommended first recipes:

- `article-workflow.md`: source-backed long-form or medium-form article.
- `social-post-workflow.md`: short post, thread, or caption with optional source and QA gates.
- `product-email-workflow.md`: product, lifecycle, launch, or sales email constrained by brand context and claims policy.

</default_recipe_types>

<guardrails>

- Do not use workflow recipes to bypass verification or copyedit when the artifact requires them.
- Do not collapse Craft, Domain, and Skeptic into one session when a recipe requires the editorial-audit workflow.
- Do not allow one lens to read another lens result before consolidation.
- Do not schedule separate rewrites per audit; consolidate first and rewrite once.
- Do not let automation turn weak sources into final content.
- Do not add a workflow recipe that requires unavailable tools without a fallback.
- Do not define a required QA gate without observable evidence, a stated review basis, or a Blocked fallback.
- Do not conflate stream workflows with one-off user instructions.
- Do not update stream recipes without explicit user approval.
- Do not call a run final unless the recipe's blockers are cleared and an authorized human approved the exact candidate. Machine QA alone yields Final candidate.
- Do not hardcode a human/AI percentage split or require a human seed for impersonal artifacts.
- Do not invent a human seed, personal viewpoint, or firsthand observation.

</guardrails>

<self_check>

1. Artifact type and stream named?
2. Required inputs and missing-input fallbacks stated?
3. Module sequence clear enough for another agent to run?
4. Artifact paths named?
5. Verification, independent audit, consolidation, one-rewrite, copyedit, and QA rules defined?
6. Task-completion acceptance claims and evidence oracles defined?
7. Human sign-off boundary and final blockers named?
8. Relationship to brand context and claims policy stated where relevant?
9. Durable update approval handled?
10. Human-contribution rule and, for public creator-voice work, final line-review basis defined?

</self_check>

</module>
