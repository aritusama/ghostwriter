<!-- <artifact type="workflow-recipe" state="system-reference" version="0.1" last_updated="2026-09-05"> -->

Version 0.1. Last updated 2026-09-05. Stable filename: `social-post-workflow.md`.

Default recipe for short social posts, captions, threads, and platform-native updates.

## When to use
Use for short public posts where speed matters, but voice, brand language, claim safety, and length limits still matter.

## Required inputs

| Input | Required? | Missing-input fallback |
|---|---|---|
| Current task | Yes | Ask or block |
| Platform | Yes | Ask or infer only if user context is clear |
| `style.md` | Conditional | Use Betterwords defaults and mark style not onboarded |
| `format.md` | Conditional | Use platform-native post shape and flag missing format brief |
| `brand-context.md` | Conditional | Skip only when the post is not brand/product related |
| `claims-policy.md` | Conditional | Block if brand/product claims are central and no policy exists |
| Sources | Conditional | Required for factual, current, comparative, or high-risk posts |

## Artifact sequence

| Step | Module | Input artifacts | Output artifacts | Blocking rule |
|---:|---|---|---|---|
| 1 | `ghostwriter-sources` | task, sources, claims policy | `source-packet.md` | Required only for factual/current/high-risk posts |
| 2 | `ghostwriter-draft` | task, briefs, brand context, claims policy, optional source packet | `draft.md` | Mark unverified if factual and no verification ran |
| 3 | `ghostwriter-verify` | draft, source packet | `claim-audit.md` | Required for factual/high-risk claims |
| 4 | `ghostwriter-copyedit` | draft or revised draft, briefs | `edited-draft.md`, `copyedit-report.md` | Light or standard depending on risk |
| 5 | `ghostwriter-qa` | current task, this recipe, candidate draft, reports, metrics, brand context, claims policy | `qa-report.md`, Final candidate status | Required before human sign-off when post is public |
| 6 | Human sign-off | exact QA-checked candidate, `qa-report.md` | `final.md` | Explicit authorized approval required |

## Verification rules
No verification for purely opinion, announcement, or low-risk posts. Light verification for current facts, names, dates, prices, product claims, comparisons, or statistics. Strict verification for legal, medical, financial, safety, regulatory, or reputational claims.

When verification runs, preserve every pass and its draft/source snapshots under the append-only history in `ghostwriter-verify.md`. Later repairs, material copyedits, or changed supporting evidence require a new `claim-audit-NNN.md` pass. QA cites the exact report applicable to the current candidate and records any purely mechanical comparison supporting continued verification.

## Copyedit rules
Light copyedit by default. Standard copyedit when the post is public, high-visibility, threaded, brand-sensitive, or paid campaign copy.

## Editorial audit rules
Skip by default. A stream recipe may require the three isolated lenses for a long thread, paid campaign, or unusually consequential public post; if required, use the same frozen-draft, consolidation, and one-rewrite contract as `article-workflow.md`.

## QA gates

| Gate | Required? | Pass condition | Evidence or oracle | Failure route |
|---|---|---|---|---|
| Task completion | Yes | Every required atomic acceptance claim from the current task and this recipe passes | Task-completion ledger with candidate contents and identity, statuses, measured outputs, receipts, or stated review bases | Owning module or human decision |
| Brand context | Conditional | Brand names, terms, and positioning match `brand-context.md` | Candidate excerpts plus `brand-context.md` references | targeted revision |
| Claims policy | Conditional | No forbidden, stale, or unsupported claims | Candidate claims plus policy and source references | `ghostwriter-verify` or targeted revision |
| Format | Yes | Platform length, line breaks, CTA, hashtags, and link behavior follow `format.md` or user task | Candidate structure plus format or task reference | targeted revision |
| Betterwords | Yes | Full guidance applied contextually to the whole post, including required-format exceptions | Actual-text editorial review basis and relevant rule references; mechanical checks alone are insufficient | `ghostwriter-copyedit` |
| Metrics | Conditional | Character count measured when platform limit matters | Current `metrics.md` value and counted scope | update `metrics.md` |

## Final status rules
Passing task-completion and public-facing gates produces Final candidate. Create `final.md` only after explicit human sign-off on the exact candidate. Do not publish factual/current claims as final if verification is required and missing.

<!-- </artifact> -->
