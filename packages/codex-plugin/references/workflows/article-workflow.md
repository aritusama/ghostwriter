<!-- <artifact type="workflow-recipe" state="system-reference" version="0.1" last_updated="2026-07-28"> -->

Version 0.1. Last updated 2026-07-28. Stable filename: `article-workflow.md`.

Default recipe for source-aware articles, essays, reports, and long-form posts.

## When to use
Use for medium or long prose where structure, evidence, voice, and final editorial quality matter.

## Required inputs

| Input | Required? | Missing-input fallback |
|---|---|---|
| Current task | Yes | Ask or block |
| `style.md` | Conditional | Use Betterwords defaults and mark style not onboarded |
| `audience.md` | Conditional | Ask for one-sentence audience or use engaged generalist default |
| `format.md` | Conditional | Use natural article structure and flag missing format brief |
| `brand-context.md` | Conditional | Skip only if no brand/product context is relevant |
| `claims-policy.md` | Conditional | Block if brand/product claims are central |
| Sources | Conditional | Required for factual, current, comparative, technical, or source-backed articles |
| Human seed | Conditional | Ask or block for creator-voice or personal-perspective articles; otherwise not required |

## Artifact sequence

| Step | Module | Input artifacts | Output artifacts | Blocking rule |
|---:|---|---|---|---|
| 1 | `ghostwriter-sources` | task, sources, `source-policy.md`, `claims-policy.md` | `source-packet.md` | Block factual article if sources are missing |
| 2 | `ghostwriter-plan` | task, human seed when required, `source-packet.md`, briefs, brand context | `content-plan.md` | Required for long, source-heavy, or argumentative work |
| 3 | `ghostwriter-draft` | task, briefs, brand context, claims policy, source packet, plan | frozen `draft.md`, optional `verification-handoff.md` | Do not edit the frozen draft while audits run |
| 4a | `ghostwriter-verify` Audit-only | frozen draft, source packet, handoff | `claim-audit.md` | Required when factual claims are material; no repair in this session |
| 4b | `ghostwriter-editorial-audit` Craft | frozen draft, Betterwords, style, format, plan | `craft-audit.md` | Separate fresh session; cannot read sibling audits |
| 4c | `ghostwriter-editorial-audit` Domain | frozen draft, source packet, brand/claims context, plan | `domain-audit.md` | Separate fresh session; cannot read sibling audits |
| 4d | `ghostwriter-editorial-audit` Skeptic | frozen draft, audience, plan, task | `skeptic-audit.md` | Separate fresh session; cannot read sibling audits |
| 5 | `ghostwriter-editorial-audit` Consolidation | three lens audits, claim audit if required, frozen draft identity | `revision-brief.md` | All required audits must target the same frozen draft |
| 6 | `ghostwriter-draft` Consolidated rewrite | frozen draft, `revision-brief.md`, source and stream constraints | `revised-draft.md` | One full rewrite only; no per-audit rewrites |
| 7 | `ghostwriter-verify` Re-verification | revised draft, source packet, claim audit, revision brief | re-verification output | Required when factual claims were changed or repaired |
| 8 | `ghostwriter-copyedit` Light | revised and re-verified draft, briefs, revision brief | `edited-draft.md`, `copyedit-report.md` | Bounded line pass; no second structural rewrite |
| 9 | `ghostwriter-verify` | edited draft, copyedit report | re-verification output | Required only if Light copyedit created claim-change warnings |
| 10 | `ghostwriter-qa` | current task, this recipe, edited draft, audits, reports, briefs, brand context, claims policy, metrics | `qa-report.md`, Final candidate status | Required before human sign-off |
| 11 | Human sign-off | exact QA-checked candidate, `qa-report.md` | `final.md` | Explicit authorized approval required; machine QA cannot finalize |

## Human contribution rules

- Creator-voice or personal-perspective articles require a human-supplied angle, notes, rough draft, firsthand observation, or explicit stance recorded in the task or `content-plan.md`.
- AI may support the drafting and editing stages, but must not invent the author's personal perspective or experience.
- For public creator-voice work, the authorized signer manually reviews the exact candidate line by line and records that review basis in `qa-report.md`. Other article types follow the workflow's stated sign-off rule.

## Editorial audit rules

- Craft, Domain, and Skeptic run as three separate fresh sibling sessions against one frozen draft.
- Launch them together when the environment supports parallel sessions. Never feed one lens result into another.
- Claim Audit-only verification runs as another sibling when factual claims require it.
- Each lens records at most five material findings and does not rewrite.
- Consolidation begins only after every required audit finishes and draft identity matches.
- `revision-brief.md` is the only audit packet consumed by the rewrite session.
- Perform one full rewrite. A second structural rewrite requires a human decision.

## Verification rules
Standard Audit-only verification by default when factual claims are material. Strict Audit-only verification for legal, medical, financial, regulatory, safety, scientific, political, reputational, high-precision technical, comparative, benchmark, or superlative claims. Re-verify the consolidated rewrite whenever factual claims changed or were repaired.

## Copyedit rules
Light copyedit after the consolidated rewrite. The Craft audit and one rewrite carry the structural work. If Light copyedit finds a structural blocker, stop for human decision instead of starting another full rewrite.

## QA gates

| Gate | Required? | Pass condition | Evidence or oracle | Failure route |
|---|---|---|---|---|
| Task completion | Yes | Every required atomic acceptance claim from the current task and this recipe passes | Task-completion ledger with artifact contents and identities, statuses, measured outputs, receipts, or stated review bases | Owning module or human decision |
| Editorial audit | Yes | Three isolated lens audits share one frozen draft, required claim audit included, revision brief ready, one rewrite completed | Matching draft identities in lens and claim audits, `revision-brief.md`, and rewrite record | `ghostwriter-editorial-audit` or human decision |
| Brand context | Conditional | Brand facts, names, and terminology match `brand-context.md` | Candidate excerpts plus `brand-context.md` references | `ghostwriter-brand` or targeted revision |
| Claims policy | Conditional | No forbidden, stale, or unsupported brand claims | Candidate claims plus policy and source references | `ghostwriter-brand`, `ghostwriter-sources`, or `ghostwriter-verify` |
| Verification status | Conditional | Required verification is complete | `claim-audit.md` status tied to the candidate version | `ghostwriter-verify` |
| Copyedit status | Yes | Copyedit complete with no unresolved claim-change warnings | `copyedit-report.md` status and warning list | `ghostwriter-copyedit` or `ghostwriter-verify` |
| Metrics | Conditional | Counts measured when length matters | Current `metrics.md` values and counted scope | update `metrics.md` and revise if needed |
| Duplication | Conditional | No unplanned near-reuse from prior pieces | Comparison result and corpus scope | targeted revision |
| External QA | Optional | Tool-specific threshold passes, if configured | Dated report tied to the candidate | route by issue type |

## Final status rules
Passing task-completion, verification, editorial-audit, copyedit, and QA gates produces Final candidate. Create `final.md` only after an authorized human explicitly approves the exact candidate and `qa-report.md` records the sign-off. For public creator-voice work, the report must also record the manual line-review basis. Truth, source, safety, legal, authorship-disclosure, and human-sign-off blockers cannot be waived by the model.

<!-- </artifact> -->
