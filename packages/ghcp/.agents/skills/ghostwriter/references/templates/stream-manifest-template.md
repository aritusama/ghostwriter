<!-- <artifact type="stream-manifest" state="stream" version="0.1" last_updated="2026-07-17"> -->

Version 0.1. Last updated 2026-07-17. Stable filename: `stream-manifest-template.md`.

The orchestrator reads this first when working in a stream. Lists active artifacts, storage locations, isolation rules, and default workflow.

<!-- <metadata> -->
<!-- <artifact_type>Stream manifest</artifact_type> -->
<!-- <state_level>Stream</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <confidence>Not applicable for manifests.</confidence> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
No durable update without user approval.
<!-- </update_rule> -->

<!-- <stream_identity required="true"> -->
## Stream identity
[Short description of the recurring stream, publication, channel, product line, or workflow this manifest governs.]
<!-- </stream_identity> -->

<!-- <stream_boundary required="true"> -->
## Stream boundary
Default: one project = one stream. State what belongs in this stream and what does not. Cross-stream reference is disallowed unless explicitly approved below.
<!-- </stream_boundary> -->

<!-- <storage_layout required="true"> -->
## Storage layout

- Stream folder: `streams/[stream-name]/`
- Pieces folder: `streams/[stream-name]/pieces/`
- Corpus folder: `streams/[stream-name]/corpus/`
- Piece folder naming: `[0001_short label]`
- Next piece number: `[0001]`

<!-- </storage_layout> -->

<!-- <active_artifacts required="true"> -->
## Active artifacts

| Artifact | File | Status | Last updated | Notes |
|---|---|---|---:|---|
| Style brief | `style.md` | Active / missing / stale | [date] | |
| Audience brief | `audience.md` | Active / missing / stale | [date] | |
| Format brief | `format.md` | Active / missing / stale | [date] | |
| Brand context | `brand-context.md` | Active / optional / missing / stale | [date] | |
| Claims policy | `claims-policy.md` | Active / optional / missing / stale | [date] | |
| Learnings | `learnings.md` | Active / missing / stale | [date] | |
| Source policy | `source-policy.md` | Active / optional / missing | [date] | |
| Corpus README | `corpus/README.md` | Active / optional / missing | [date] | |
| Workflow recipes | `workflows/` | Active / optional / missing | [date] | |
| Pieces index | `pieces/` | Active / missing | [date] | |

<!-- </active_artifacts> -->

<!-- <default_workflow required="true"> -->
## Default workflow
[Quick / Onboarding / Normal / Source-heavy / Copyedit-heavy / Post-edit / custom. Names the mode `ghostwriter` should default to for this stream. See `ghostwriter.md` for full mode descriptions.]
<!-- </default_workflow> -->

<!-- <default_module_sequence required="false"> -->
## Default module sequence
[Example for audit-heavy prose: "Brand/context check -> sources -> plan -> frozen draft -> independent claim/Craft/Domain/Skeptic audits -> consolidate -> one rewrite -> re-verify -> Light copyedit -> QA -> Final candidate -> human sign-off -> final." Optional; useful for streams with non-default flows.]
<!-- </default_module_sequence> -->

<!-- <human_signoff_policy required="true"> -->
## Human sign-off policy
[Who may approve a Final candidate, how the exact candidate is identified, and where sign-off is recorded. Default: `qa-report.md`; `final.md` is not created before explicit approval.]
<!-- </human_signoff_policy> -->

<!-- <workflow_recipes required="false"> -->
## Workflow recipes

| Recipe | File | Artifact type | Status | Notes |
|---|---|---|---|---|
| [recipe name] | `workflows/[recipe].md` | [article / post / email / report / other] | Active / draft / stale | |

<!-- </workflow_recipes> -->

<!-- <production_text_boundary required="false"> -->
## Production text boundary
[Fenced code block / blockquote / BEGIN-END markers / platform-native field. Defaults to fenced code block if unspecified.]
<!-- </production_text_boundary> -->

<!-- <artifact_tag_policy required="true"> -->
## Artifact tag policy
Use hidden XML-like tags inside Markdown HTML comments for process artifacts. Keep visible content as normal Markdown headings, tables, and bullets. Do not put process tags inside the production text body.
<!-- </artifact_tag_policy> -->

<!-- <counting_policy required="false"> -->
## Counting policy
When length matters, run actual production-text counts and record them in each piece's `metrics.md`. Do not estimate character or word counts.
<!-- </counting_policy> -->

<!-- <cross_stream_references required="false"> -->
## Cross stream references

| Source stream | Approved by | Approved use | Re-onboarding needed | Notes |
|---|---|---|---|---|
| [stream] | [person/date] | [fork / compare / derive / modify] | [yes/no + what] | |

<!-- </cross_stream_references> -->

<!-- <stable_assumptions required="false"> -->
## Stable assumptions
[Assumptions that persist across pieces in this stream. E.g., "All pieces target Ukrainian readers." "All pieces appear on Substack." Keep short.]
<!-- </stable_assumptions> -->

<!-- <known_risks required="false"> -->
## Known risks
[Cross-stream contamination, stale briefs, source weakness, format drift, missing headings, editor conflicts, corpus bloat. Anything to watch.]
<!-- </known_risks> -->

<!-- <open_onboarding_gaps required="false"> -->
## Open onboarding gaps
[Missing briefs, outdated artifacts, unresolved decisions.]
<!-- </open_onboarding_gaps> -->

<!-- <change_log> -->
## Change log
- [YYYY-MM-DD] [Change] [Approved by]
<!-- </change_log> -->

<!-- </artifact> -->

