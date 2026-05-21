# ghostwriter

Version 0.1. Last updated 2026-05-21. Stable filename: `README.md`.

A modular instruction system for producing humanized, audience-fit, source-aware long-form text with LLMs.

The system is built around five pillars: how text should sound (style), who reads it (audience), what shape it takes (format), what evidence backs it (sources), and what gets learned from each cycle (learnings). A controller (`ghostwriter.md`) routes work between modules. Two underlying rule sets (`betterwords.md` for production text, `straightwords.md` for conversation) govern quality at the sentence level.

This is the standard operating version. There is no separate compact or expanded tier; load the smallest stable context that fits the task.

The system is model-agnostic. It works with frontier LLMs loaded as system instructions, project files, or pasted into chat.

## Workflow At A Glance

![Ghostwriter modular workflow: modules create artifacts and artifacts carry context through the workflow.](docs/assets/ghostwriter.png)

This is a simplified workflow map. Some artifacts are conditional: `content-plan.md` appears when planning runs, `claim-audit.md` and `revised-draft.md` appear when verification runs, and `final.md` is created after human review or publication edits.

## What's in this repo

**Core rules** (`source/core/`):
- `betterwords.md`: production-text quality rules, vendored from the standalone Betterwords repository
- `straightwords.md`: conversational register rules, vendored from the standalone Straightwords repository

**Orchestrator** (`source/orchestrator/`):
- `ghostwriter.md`: controller; routes work, manages artifact state, decides which module runs

**Modules** (`source/modules/`):
- `ghostwriter-style.md`: builds stream-level `style.md`
- `ghostwriter-audience.md`: builds stream-level `audience.md`
- `ghostwriter-format.md`: builds stream-level `format.md`
- `ghostwriter-sources.md`: builds per-piece `source-packet.md`
- `ghostwriter-plan.md`: builds per-piece `content-plan.md`
- `ghostwriter-draft.md`: produces production-text draft
- `ghostwriter-verify.md`: audits claims against the source packet
- `ghostwriter-copyedit.md`: line-edits and copyedits the draft
- `ghosteditor.md`: post-edit learning loop

**Templates** (`source/templates/`):
- `stream-manifest-template.md`: registry of active artifacts for a stream
- `style-brief-template.md`, `audience-brief-template.md`, `format-brief-template.md`: stream-level briefs
- `learnings-template.md`: approved learnings from edit cycles
- `corpus-readme-template.md`: inventory for large stream corpora kept outside briefs
- `source-policy-template.md`: optional stream-level source rules
- `source-packet-template.md`, `content-plan-template.md`: per-piece work artifacts
- `verification-handoff-template.md`, `claim-audit-template.md`: verify-module artifacts
- `copyedit-report-template.md`: copyedit-module artifact
- `piece-learnings-template.md`: piece-local learning candidates before stream-level approval
- `illustrations-suggestions-template.md`: visual placeholders and external illustration tasks
- `metrics-template.md`: measured character and word counts

**Deployment:**
- `docs/integrations.md`: how to load the system on different platforms
- `packages/codex-plugin/`: Codex plugin package
- `packages/ghcp/`: GitHub Copilot / Agent Skills package source
- `betterwords.lock.json`: pinned standalone Betterwords version bundled in this Ghostwriter release
- `straightwords.lock.json`: pinned standalone Straightwords version bundled in this Ghostwriter release
- `scripts/sync-betterwords.ps1`: sync/check script for the bundled Betterwords snapshot
- `scripts/sync-straightwords.ps1`: sync/check script for the bundled Straightwords snapshot

## Core rule sources of truth

The standalone [aritusama/betterwords](https://github.com/aritusama/betterwords) repository is the source of truth for `betterwords.md`.

Ghostwriter vendors a pinned snapshot so releases are self-contained. Do not edit Ghostwriter's bundled Betterwords copies directly. Update Betterwords in the standalone repository first, tag that release, then sync the pinned snapshot into Ghostwriter.

The current pin is recorded in `betterwords.lock.json`. To check that all bundled copies match the standalone checkout:

```powershell
.\scripts\sync-betterwords.ps1 -Check
```

To sync from the local standalone checkout at `betterwords-release/` and rebuild the GHCP zip into ignored `dist/`:

```powershell
.\scripts\sync-betterwords.ps1 -SyncCodexCache -RebuildGhcpZip
```

The private standalone `aritusama/straightwords` repository is the source of truth for `straightwords.md`.

Ghostwriter vendors a pinned snapshot so releases are self-contained. Do not edit Ghostwriter's bundled Straightwords copies directly. Update Straightwords in the standalone repository first, tag that release, then sync the pinned snapshot into Ghostwriter.

The current pin is recorded in `straightwords.lock.json`. To check that all bundled copies match the standalone checkout:

```powershell
.\scripts\sync-straightwords.ps1 -Check
```

To sync from the local standalone checkout at `straightwords-release/` and rebuild the GHCP zip into ignored `dist/`:

```powershell
.\scripts\sync-straightwords.ps1 -SyncCodexCache -RebuildGhcpZip
```

## Artifact lifetimes

The system uses four artifact levels. Understanding these is the fastest way to use the system correctly.

- **Global**: stable across all streams. `betterwords.md`, `straightwords.md`, `ghostwriter.md`, module files.
- **Stream**: durable for a recurring stream of work (a publication, channel, product line, client). Default is one project = one stream. `stream-manifest.md`, `style.md`, `audience.md`, `format.md`, `learnings.md`, optionally `source-policy.md`, plus `corpus/` and `pieces/`.
- **Piece**: created for one specific piece inside the stream. `source-packet.md`, `content-plan.md`, `draft.md`, `verification-handoff.md`, `claim-audit.md`, `revised-draft.md`, `edited-draft.md`, `copyedit-report.md`, `final.md`, `piece-learnings.md`, `illustrations-suggestions.md`, `metrics.md`.
- **Session**: temporary, doesn't persist. Current task, one-off overrides, working assumptions.

A user with three streams of work has three sets of stream artifacts. Each new piece gets its own piece artifacts; the stream artifacts are reused.

## How to start

**First time, trying it out:**

1. Open a chat with your preferred LLM.
2. Paste `betterwords.md` and `straightwords.md`.
3. Send a short writing task.
4. Compare to a baseline (the same task without these rules).

If the difference is real, continue. If not, file the system and move on.

**Onboarding a recurring stream:**

1. Load `betterwords.md`, `straightwords.md`, `ghostwriter.md`, and `ghostwriter-style.md` / `ghostwriter-audience.md` / `ghostwriter-format.md`.
2. Tell the orchestrator the stream you are onboarding.
3. Provide 2-5 sample pieces (your own or references) and answer the brief-building questions.
4. The orchestrator routes to each module; each module produces its brief using the template.
5. Save the briefs as stream artifacts. Large scans or archives go in `corpus/`, with only distilled rules copied into briefs.

**Writing a new piece in an existing stream:**

1. Load `betterwords.md`, `straightwords.md`, `ghostwriter.md`, the stream artifacts (`style.md`, `audience.md`, `format.md`, `learnings.md`).
2. Create or select a numbered piece folder under `streams/[stream-name]/pieces/[0001_short label]/`.
3. Load `ghostwriter-sources.md` and `ghostwriter-draft.md` for the active work.
4. Provide the task and sources. Orchestrator routes through sources → plan (if needed) → draft → verify (if factual) → copyedit (if production quality is required). Stream work should be saved as Markdown artifacts in the piece folder, not only pasted into chat.

**Learning from edits:**

1. After publication or human editing, open a fresh session.
2. Load `betterwords.md`, `ghosteditor.md`, the stream's `learnings.md` if any, and the relevant stream briefs.
3. Provide the LLM draft (post-copyedit `edited-draft.md` for prose artifacts, or the raw `draft.md` if no copyedit ran) and the human-edited final.
4. The module writes or updates `piece-learnings.md`, then proposes approved additions to stream-level `learnings.md`. Review before promoting.

## Folder structure

```
ghostwriter/
  README.md
  LICENSE
  betterwords.lock.json
  straightwords.lock.json
  scripts/
    sync-betterwords.ps1
    sync-straightwords.ps1
  docs/
    integrations.md
  source/
    core/
      betterwords.md
      straightwords.md
    orchestrator/
      ghostwriter.md
    modules/
      ghostwriter-style.md
      ghostwriter-audience.md
      ghostwriter-format.md
      ghostwriter-sources.md
      ghostwriter-plan.md
      ghostwriter-draft.md
      ghostwriter-verify.md
      ghostwriter-copyedit.md
      ghosteditor.md
    templates/
      stream-manifest-template.md
      style-brief-template.md
      audience-brief-template.md
      format-brief-template.md
      learnings-template.md
      corpus-readme-template.md
      source-policy-template.md
      source-packet-template.md
      content-plan-template.md
      verification-handoff-template.md
      claim-audit-template.md
      copyedit-report-template.md
      piece-learnings-template.md
      illustrations-suggestions-template.md
      metrics-template.md
  packages/
    codex-plugin/
    ghcp/
      .agents/
      .github/
  dist/                       # ignored; generated release assets
```

User-owned stream folders:

```
streams/
  [stream-name]/
    stream-manifest.md
    style.md
    audience.md
    format.md
    learnings.md
    source-policy.md       # optional
    corpus/
      README.md
      raw/
      processed/
      indexes/
      archives/
    pieces/
      [0001_short label]/
        source-packet.md
        content-plan.md         # if planning ran
        draft.md
        verification-handoff.md
        claim-audit.md          # if verification ran
        revised-draft.md        # if claim repairs applied
        edited-draft.md         # if copyedit ran
        copyedit-report.md      # if copyedit ran
        final.md
        piece-learnings.md
        illustrations-suggestions.md
        metrics.md
```

The `streams/` folder is user-owned and normally lives outside the system repo.

Legacy package layout inside generated GHCP zip:

```
GHCP Ghostwriter.zip
  .agents/
  .github/
```

Codex plugin source lives in `packages/codex-plugin/`.

## Format conventions

System files use structured markdown with XML-style tags (`<scope>`, `<inputs>`, `<process>`, `<output>`, `<guardrails>`, `<self_check>`) for module sections. Artifact templates keep XML-style tags inside Markdown HTML comments so the editable source remains structured while Markdown preview shows normal headings, tables, and bullets.

This is not machine-validated XML. It is a markdown convention that uses XML-shaped tags for human and LLM readability. For actual piece text, keep process tags outside the production body.

`betterwords.md` uses severity tags inline: `[hard ban]`, `[default avoid]`, `[density warning]`, `[audit trigger]`. The same tags appear where relevant in `straightwords.md` and in some module guardrails.

All system files use stable filenames (e.g., `ghostwriter.md`, not `ghostwriter-v0.1.md`). The version number and last-updated date sit inside the file. References between files use the stable filename.

## Loading order

When loading the system into a platform that supports persistent instructions:

1. `betterwords.md` and `straightwords.md` into instructions (high-priority, binding).
2. `ghostwriter.md` orchestrator and relevant module files as project files.
3. Stream artifacts for the active stream as project files.
4. `learnings.md` for the active stream as a project file.

When pasting into chat, same order, one message at a time. See `docs/integrations.md` for platform-specific details.

## Token budget

Loading all modules plus an onboarded stream with active learnings runs around 15,000-25,000 words. Frontier LLMs handle this comfortably. For Quick one-off tasks, load only `betterwords.md` + `straightwords.md` + `ghostwriter.md`; the orchestrator routes the rest.

## Maintenance

Files change at different rates:

- `source/core/`, `source/orchestrator/`, `source/modules/`, `source/templates/`: stable. Pull updates from the repo periodically.
- Stream briefs (`style.md`, `audience.md`, `format.md`): medium. Refresh when voice shifts, audience changes, or format requirements evolve.
- `piece-learnings.md`: active within one piece. It collects candidates from inline edits, manual Markdown edits, copyedit, verify, and post-edit comparison.
- `learnings.md`: active at stream level. Updates only after approved promotion from piece learning or explicit durable instruction.

Stream briefs and learnings are user-owned. They never come from the repo.

## What this system is not

Not a substitute for human editing. The final pass on consequential work should still go to a human reader.

Not a guarantee of factual accuracy. The verify module reduces but does not eliminate the risk of confident-sounding wrong claims. For high-stakes factual work, verify against primary sources outside the LLM.

Not a fixed product. The rules will date as LLM defaults shift; refresh `betterwords.md`'s vocabulary watchlist and pattern bans as new tells become prominent.

Not a way to hide authorship where disclosure is required. Use it as a writing aid, not as concealment.

