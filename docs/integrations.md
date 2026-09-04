# ghostwriter integrations

Version 0.1. Last updated 2026-07-31. Stable filename: `integrations.md`.

Deployment guide for the ghostwriter system across common LLM environments. Not a writing module; covers how to load, combine, and maintain the instruction set.

## The system

Writing behavior lives in these files. The system is one operating tier; there is no separate compact or expanded version. Load the smallest stable context that can do the job.

**Core rules** (`source/core/`):
- `betterwords.md`: production-text quality rules, vendored from the standalone Betterwords repository
- `straightwords.md`: conversational register rules, vendored from the standalone Straightwords repository
- `technicalwords.md`: controlled technical-English rules, vendored from the standalone Technicalwords repository

**Orchestration** (`source/orchestrator/`):
- `ghostwriter.md`: controller; routes work, manages artifact state

**Modules** (`source/modules/`):
- `ghostwriter-style.md`: builds `style.md`
- `ghostwriter-audience.md`: builds `audience.md`
- `ghostwriter-format.md`: builds `format.md`
- `ghostwriter-ste.md`: optional official-source review module, loaded only when ASD-STE100 compliance is explicit
- `ghostwriter-brand.md`: builds `brand-context.md` and `claims-policy.md`
- `ghostwriter-workflow.md`: builds reusable workflow recipes
- `ghostwriter-sources.md`: builds per-piece `source-packet.md`
- `ghostwriter-plan.md`: builds per-piece `content-plan.md`
- `ghostwriter-draft.md`: produces `draft.md`
- `ghostwriter-verify.md`: produces `claim-audit.md`; technical-editor pass
- `ghostwriter-editorial-audit.md`: produces three isolated lens audits and `revision-brief.md`
- `ghostwriter-copyedit.md`: produces `edited-draft.md` and `copyedit-report.md`; line-editing pass
- `ghostwriter-qa.md`: produces `qa-report.md`; task-completion evidence, machine quality gates, and human-sign-off finalization boundary
- `ghosteditor.md`: post-edit learning loop

**Templates** (`source/templates/`): `stream-manifest-template.md`, `style-brief-template.md`, `audience-brief-template.md`, `format-brief-template.md`, `brand-context-template.md`, `claims-policy-template.md`, `workflow-recipe-template.md`, `learnings-template.md`, `corpus-readme-template.md`, `source-policy-template.md`, `source-packet-template.md`, `content-plan-template.md`, `verification-handoff-template.md`, `claim-audit-template.md`, `editorial-lens-audit-template.md`, `revision-brief-template.md`, `copyedit-report-template.md`, `qa-report-template.md`, `piece-learnings-template.md`, `illustrations-suggestions-template.md`, `metrics-template.md`.

**Workflow recipes** (`source/workflows/`): `article-workflow.md`, `social-post-workflow.md`, `product-email-workflow.md`.

## Betterwords release binding

The standalone `https://github.com/aritusama/betterwords` repository is the source of truth for `betterwords.md`. Ghostwriter bundles a pinned snapshot for self-contained releases.

Before releasing Ghostwriter:

1. Confirm the sibling `betterwords/` checkout is clean and contains the intended release tag. Use `-UpstreamPath` for another checkout.
2. Run `.\scripts\sync-betterwords.ps1 -Check` for the bundled pin and `-CheckUpstream` separately to verify its upstream identity.
3. If updating the bundled copy, run `.\scripts\sync-betterwords.ps1 -Tag v2.1.6 -RebuildGhcpZip`, substituting the intended tag. The zip is generated under ignored `dist/`.
4. Commit `betterwords.lock.json` with the synced Betterwords copies.
5. In Ghostwriter release notes, state the bundled Betterwords tag, for example: "Bundles Betterwords v2.1.6."

Do not edit Ghostwriter's vendored Betterwords copies directly. If the rule belongs to Betterwords, change it upstream first.

## Straightwords release binding

The private standalone `https://github.com/aritusama/straightwords` repository is the source of truth for `straightwords.md`. Ghostwriter bundles a pinned snapshot for self-contained releases.

Before releasing Ghostwriter:

1. Confirm the sibling `straightwords/` checkout is clean and contains the intended release tag. Use `-UpstreamPath` for another checkout.
2. Run `.\scripts\sync-straightwords.ps1 -Check` for the bundled pin and `-CheckUpstream` separately to verify its upstream identity.
3. If updating the bundled copy, run `.\scripts\sync-straightwords.ps1 -Tag v0.1.0 -RebuildGhcpZip`, substituting the intended tag. The zip is generated under ignored `dist/`.
4. Commit `straightwords.lock.json` with the synced Straightwords copies.
5. In Ghostwriter release notes, state the bundled Straightwords tag, for example: "Bundles Straightwords v0.1.0."

Do not edit Ghostwriter's vendored Straightwords copies directly. If the rule belongs to Straightwords, change it upstream first.

## Technicalwords release binding

The standalone `https://github.com/aritusama/technicalwords` repository is the source of truth for `technicalwords.md` and the standalone Technicalwords skill. Ghostwriter bundles a pinned snapshot for self-contained releases.

Before releasing Ghostwriter:

1. Confirm the sibling `technicalwords/` checkout is clean and contains the intended release tag. Use `-UpstreamPath` for another checkout.
2. Run `.\scripts\sync-technicalwords.ps1 -Check` for the bundled pin and `-CheckUpstream` separately to verify its upstream identity.
3. If updating the bundled copy, run `.\scripts\sync-technicalwords.ps1 -Tag v1.0.0 -RebuildGhcpZip`, substituting the intended tag. The zip is generated under ignored `dist/`.
4. Commit `technicalwords.lock.json` with the synced Technicalwords copies.
5. In Ghostwriter release notes, state the bundled Technicalwords tag, for example: "Bundles Technicalwords v1.0.0."

Do not edit Ghostwriter's vendored Technicalwords copies directly. If the rule belongs to Technicalwords, change it upstream first.

After all imports, run `python -B scripts/validate.py --sync --release --rebuild-ghcp-zip` and `python -B -m unittest discover -s scripts/tests -v`. Release validation requires exact released pins and checks package structure. Model behavior still requires editorial review. Installed-cache updates are separate: add `-SyncCodexCache` to an import only when that update is requested.

## Format conventions

System files use structured markdown with XML-style tags (`<scope>`, `<inputs>`, `<process>`, `<output>`, `<guardrails>`, `<self_check>`) for module sections. Artifact templates keep the same tag style inside Markdown HTML comments, with `required` and `condition` attributes. The tags help the agent parse structure unambiguously while Markdown preview stays clean.

This is not machine-validated XML. It is a markdown convention that uses XML-shaped tags for human and LLM readability. Keep process tags outside the production body of actual drafts and finals.

`betterwords.md` uses `[N]` for truth and sourcing rules, `[H]` for hard bans, `[D]` for density warnings, `[A]` for default avoids, and `[C]` for contextual audit triggers. Straightwords and some module guardrails use expanded labels.

## Core principle

Load the smallest stable context that can do the job. Do not load every module for every task. The orchestrator handles routing; it does not need every module loaded to know they exist.

## Three modes of deployment

### Mode 1: Paste-into-chat

No persistence. Paste relevant files into chat at session start. Works on any LLM interface that accepts long messages.

Standard writing session, paste in order:
1. `betterwords.md`
2. `straightwords.md`
3. `ghostwriter.md`
4. Stream artifacts: `style.md`, `audience.md`, `format.md`, `brand-context.md`, `claims-policy.md`, `learnings.md`, `source-policy.md` as relevant

For a pure one-off draft, rewrite, line edit, or writing-pattern audit, load only Betterwords. In Audit mode, return exact excerpts, rule numbers and named patterns, explanations, and concise corrections without silently rewriting or inferring authorship.
5. Module file for the current task (e.g., `ghostwriter-draft.md`)
6. Workflow recipe if one applies
7. Current task and sources

After pasting, send a short orientation: "These are my standing instructions for writing work. Acknowledge you've read them and we'll start." Don't ask the agent to restate or summarize the instructions.

**When Mode 1 fits:**
- First-time validation of the system on a new use case.
- One-off or occasional writing tasks.
- Sensitive work the user doesn't want persisted in vendor storage.
- Cross-platform users who switch LLMs frequently.

### Mode 2: Project or system instructions

The platform stores files persistently and loads them automatically.

**Claude Projects:**
- Project instructions: `betterwords.md` + `straightwords.md` combined.
- Project files: `ghostwriter.md`, relevant module files, stream artifacts, workflow recipes, learnings.
- One project per stream. The model does not have to disambiguate which brief applies.

**ChatGPT Projects (preferred over Custom GPTs when available):**
- Project instructions: `betterwords.md` + `straightwords.md`.
- Project files: orchestrator, modules, stream artifacts.
- One project per stream. Do not load several streams as template references unless the user explicitly approves cross-stream derivation.
- Custom GPT instructions cap around 8,000 characters, which is tight; use Projects when the platform supports them.

**Gemini Gems:**
- System instructions: `betterwords.md` + `straightwords.md`.
- One Gem per stream.

**Where the platform distinguishes high-priority instructions from reference files:**
- High-priority (binding rules): `betterwords.md`, `straightwords.md`, `ghostwriter.md`.
- Reference (consulted when relevant): module files, briefs, brand context, claims policy, workflow recipes, learnings.

**When Mode 2 fits:**
- Daily writing on a stable set of streams.
- Users who want the system loaded by default without per-session file loading.

### Mode 3: API integration

Programmatic load via API. Required for automated pipelines, custom tooling, or multi-step workflows.

System prompt: `betterwords.md` + `straightwords.md` + `ghostwriter.md`.

Context messages: module files (selected per task), stream artifacts, workflow recipe, per-piece artifacts, the task itself.

Use prompt caching (Anthropic's, OpenAI's similar features) to avoid paying for the same tokens repeatedly across requests. Version your instruction files; pin versions in production code.

## Token budget guidance

Loading the full set of modules and stream artifacts for an onboarded stream runs around 15,000-25,000 words. Frontier LLMs handle this comfortably. Smaller local models may not.

**Reduce load when:**
- The task is a pure one-off draft, rewrite, line edit, or writing-pattern audit: load only Betterwords. Use Ghostwriter Quick only when sources, stream state, planning, verification, or another module is needed.
- Working on a single module's output: load `betterwords.md` + `straightwords.md` + `ghostwriter.md` + just that module + relevant briefs.
- Drafting a known piece: load briefs, brand context, claims policy, workflow recipe, and `ghostwriter-draft.md`; skip the other module files.
- Copyediting a draft: load `betterwords.md`, `ghostwriter-copyedit.md`, the draft, and any available style/audience/format/brand/claims/claim-audit artifacts.
- Running an editorial lens: load `ghostwriter-editorial-audit.md`, the frozen draft, and only that lens's required inputs. Use one fresh session each for Craft, Domain, and Skeptic. Never load sibling lens outputs.
- Consolidating editorial audits: open a fourth fresh session with `ghostwriter-editorial-audit.md`, all three lens audits, the claim audit when required, and the shared frozen-draft identity. Output `revision-brief.md`.
- Running final QA: open a fresh session when possible and load `betterwords.md`, `ghostwriter-qa.md`, the current task, candidate draft and identity, workflow recipe, relevant stream artifacts, status artifacts (`craft-audit.md`, `domain-audit.md`, `skeptic-audit.md`, `revision-brief.md`, `claim-audit.md`, `copyedit-report.md`, `metrics.md`) when required, and any explicit completion claims from the producing session. Prefer read-only tools. Finalization also needs explicit human sign-off tied to the exact candidate.

## Recommended folder structure

```
ghostwriter/
  README.md
  LICENSE
  betterwords.lock.json
  straightwords.lock.json
  technicalwords.lock.json
  scripts/
    sync-betterwords.ps1
    sync-straightwords.ps1
    sync-technicalwords.ps1
  docs/
    integrations.md
  source/
    core/
      betterwords.md
      straightwords.md
      technicalwords.md
    orchestrator/
      ghostwriter.md
    modules/
      ghostwriter-style.md
      ghostwriter-audience.md
      ghostwriter-format.md
      ghostwriter-ste.md
      ghostwriter-brand.md
      ghostwriter-workflow.md
      ghostwriter-sources.md
      ghostwriter-plan.md
      ghostwriter-draft.md
      ghostwriter-verify.md
      ghostwriter-editorial-audit.md
      ghostwriter-copyedit.md
      ghostwriter-qa.md
      ghosteditor.md
    templates/
      stream-manifest-template.md
      style-brief-template.md
      audience-brief-template.md
      format-brief-template.md
      brand-context-template.md
      claims-policy-template.md
      workflow-recipe-template.md
      learnings-template.md
      corpus-readme-template.md
      source-policy-template.md
      source-packet-template.md
      content-plan-template.md
      verification-handoff-template.md
      claim-audit-template.md
      editorial-lens-audit-template.md
      revision-brief-template.md
      copyedit-report-template.md
      qa-report-template.md
      piece-learnings-template.md
      illustrations-suggestions-template.md
      metrics-template.md
    workflows/
      article-workflow.md
      social-post-workflow.md
      product-email-workflow.md
  packages/
    codex-plugin/
    ghcp/
      .agents/
      .github/
  dist/                       # ignored; generated release assets
```

User-owned stream folders usually live outside the system repo:

```text
streams/
  [stream-name]/
    stream-manifest.md
    style.md
    audience.md
    format.md
    brand-context.md
    claims-policy.md
    learnings.md
    source-policy.md
    corpus/
      README.md
      raw/
      processed/
      indexes/
      archives/
    workflows/
      [recipe-name].md
    pieces/
      [0001_short label]/
        source-packet.md
        content-plan.md
        draft.md
        verification-handoff.md
        claim-audit.md
        craft-audit.md
        domain-audit.md
        skeptic-audit.md
        revision-brief.md
        revised-draft.md
        edited-draft.md
        copyedit-report.md
        qa-report.md
        final.md
        piece-learnings.md
        illustrations-suggestions.md
        metrics.md
```

Generated GHCP release zips keep the legacy package layout at zip root:

```text
GHCP Ghostwriter.zip
  .agents/
  .github/
```

## Source format preference

When the user has flexibility in how source material is supplied:

- **.md (Markdown) is strongest.** Cheapest in tokens, easiest to parse, no rendering overhead.
- **Plain .txt** is similarly efficient.
- **PDF and .docx** work but cost more tokens and risk parsing errors. If a choice exists between .md and .pdf of the same content, .md is better.
- **Web pages** work but the agent must fetch and clean them; better to save cleaned text to markdown once and reuse.
- **Images / screenshots** require visual processing; reserve for cases where the visual content is the point.

State this once if the user is choosing source format. Do not nag a user who has already decided.

## Multi-platform workflow

Some users run writing tasks across two or three platforms in sequence. A common pattern:

1. **Research:** generate research notes for the source packet on a platform with strong web access or research tooling. Output saved as markdown.
2. **Brand and workflow setup:** when the stream is brand/product-sensitive, maintain `brand-context.md`, `claims-policy.md`, and a workflow recipe before drafting.
3. **Drafting:** load the system on the writing platform; produce the draft using briefs, brand context, claims policy, workflow recipe, and source packet. For creator-voice or personal-perspective work, record the human-supplied angle, notes, rough draft, firsthand observation, or explicit stance before drafting. For stream work, save the draft and companion artifacts in the numbered piece folder, not only in chat.
4. **Freeze the draft:** record one stable draft version and SHA-256 when available. Do not edit it while audits run.
5. **Sibling audits:** open separate fresh sessions for Craft, Domain, and Skeptic. Run claim Audit-only verification as another sibling when factual. Each session sees the same frozen draft and no sibling output.
6. **Consolidation:** after every required audit finishes, open a new session and produce `revision-brief.md`.
7. **One rewrite:** run `ghostwriter-draft` in Consolidated rewrite mode once. Output: `revised-draft.md`.
8. **Re-verification and copyedit:** re-verify factual changes, then run bounded Light copyedit. Re-verify again only if Light copyedit produced claim-change warnings.
9. **Final QA:** run `ghostwriter-qa` in a fresh session when possible. Decompose the current task and recipe into atomic acceptance claims, cite observed evidence or a stated review basis for every required claim, then run the remaining quality gates. Passing task completion and machine gates produces Final candidate and `qa-report.md`.
10. **Human sign-off:** an authorized human approves the exact candidate recorded in `qa-report.md`; only then create `final.md`. Public creator-voice work requires manual line review and a recorded review basis.
11. **Post-edit:** compare the final model candidate with the human-approved final in `ghosteditor`; record `piece-learnings.md` and propose approved stream-level additions to `learnings.md`.

Multi-platform workflows require multiple subscriptions and significant orchestration. Most writing work does not need it; single-platform Mode 2 with all modules loaded handles the majority of cases.

## Failure modes

- **Instructions silently truncated.** Some platforms truncate over a length limit without warning. Test by asking the agent to confirm specific rules from the end of the instruction set; if it cannot, instructions were truncated.
- **File-as-knowledge degradation.** When a platform loads files as searchable knowledge rather than binding instructions, the model may reference them only when relevant. Symptom: agent produces text with banned vocabulary even though `betterwords.md` is "loaded." Solution: move `betterwords.md` from files to system instructions.
- **Cross-stream brief contamination.** Multiple stream briefs loaded simultaneously can mix. Symptom: voice from stream A appearing in stream B drafts. Solution: one project per stream.
- **Chat-only stream outputs.** A full-flow stream piece gets pasted into chat but no `draft.md`, `edited-draft.md`, or `final.md` is saved. Solution: create the piece folder before drafting and treat files as the source of truth.
- **Estimated counts.** The model says an article is "around" a target length without counting. Solution: run an actual production-text count and save it in `metrics.md`.
- **Stale briefs.** Briefs drift from current preferences over time if not refreshed. Symptom: drafts follow the brief but feel off. Solution: refresh affected briefs, or run `ghosteditor` to surface drift.
- **Stale brand or claims policy.** Product, offer, or proof points change but `brand-context.md` or `claims-policy.md` still looks active. Symptom: drafts use old positioning or unsafe claims. Solution: refresh with `ghostwriter-brand` and mark old claims stale.
- **Workflow drift.** A stream repeatedly skips verification, copyedit, or QA because the recipe does not match actual risk. Symptom: recurring late-stage fixes. Solution: refresh the workflow recipe.
- **False completion.** A delivery says the requested work is done, but files, statuses, measurements, or receipts do not prove it. Solution: keep an atomic task-completion ledger in `qa-report.md`; a required claim without usable evidence is Fail or Blocked.
- **Lens contamination.** Craft sees Domain findings, or Skeptic reacts to Craft. Symptom: three reports converge on the same framing and lose independent pressure. Solution: rerun each lens in a separate fresh session against the frozen draft, then consolidate afterward.
- **Rewrite multiplication.** Each audit triggers its own rewrite. Symptom: claim drift, voice flattening, and no stable version to verify. Solution: finish all audits, produce one `revision-brief.md`, then rewrite once.
- **Premature finalization.** Machine QA creates `final.md` without human approval. Solution: stop at Final candidate and record explicit sign-off on the exact candidate in `qa-report.md`.
- **Model updates breaking onboarding fit.** Platform updates the underlying model and the same instructions produce different output. Mode 2 users notice first; Mode 3 users with pinned model versions are protected until they update. Re-validate `betterwords.md` rules and adjust if needed.

## Migration paths

**From no system to Mode 1:** paste `betterwords.md` into a chat. Run a small writing task. Compare to baseline. If the difference is real, load `straightwords.md` and `ghostwriter.md`, run a longer session.

**From Mode 1 to Mode 2:** identify a regular stream of work. Set up a project for that stream. Move `betterwords.md` and `straightwords.md` to instructions, modules and briefs to files. Use the project for a week, then evaluate.

**From Mode 2 to Mode 3:** required when automation enters. Briefs and learnings become inputs to application code. Migration is mostly engineering: code that selects briefs per request, handles the API, logs and monitors output. Instruction files do not change.

## Maintenance

Files change at different rates:

- `source/core/`, `source/orchestrator/`, `source/modules/`, `source/templates/`: stable. Pull updates from the repo periodically.
- Stream briefs (`style.md`, `audience.md`, `format.md`): medium. Refresh when voice shifts, audience changes, or format requirements evolve.
- Brand and workflow artifacts (`brand-context.md`, `claims-policy.md`, `workflows/`): medium. Refresh when products, offers, claims, proof points, legal rules, or repeated process steps change.
- `learnings.md`: active. Updates after every `ghosteditor` cycle.

Stream briefs and learnings are user-owned. They never come from the repo.

