<!-- <artifact type="workflow-recipe" state="system-reference" version="0.1" last_updated="2026-09-05"> -->

Version 0.1. Last updated 2026-09-05. Stable filename: `product-email-workflow.md`.

Default recipe for product emails, launch emails, lifecycle emails, sales emails, and newsletter-style product updates.

## When to use
Use for email copy where brand context, offer clarity, audience fit, compliance, and claim control matter.

## Required inputs

| Input | Required? | Missing-input fallback |
|---|---|---|
| Current task | Yes | Ask or block |
| Email goal | Yes | Ask: announce, activate, sell, retain, re-engage, educate |
| Audience segment | Yes | Ask or use `audience.md` if unambiguous |
| Offer or CTA | Yes | Ask or block |
| `brand-context.md` | Yes | Block if product/offer facts are missing |
| `claims-policy.md` | Yes | Block if claim policy is missing and claims are material |
| `style.md` / `format.md` | Conditional | Use defaults and flag missing briefs |
| Sources | Conditional | Required for performance, benchmark, price, availability, or comparative claims |

## Artifact sequence

| Step | Module | Input artifacts | Output artifacts | Blocking rule |
|---:|---|---|---|---|
| 1 | `ghostwriter-sources` | task, offer facts, sources, claims policy | `source-packet.md` | Required for factual/current/comparative claims |
| 2 | `ghostwriter-plan` | task, audience, format, brand context | `content-plan.md` | Required for multi-email sequences or complex offers |
| 3 | `ghostwriter-draft` | task, brand context, claims policy, briefs, source packet, plan | `draft.md` | Do not invent offer details |
| 4 | `ghostwriter-verify` | draft, source packet | `claim-audit.md`, optional `revised-draft.md` | Required for product, pricing, availability, or comparative claims |
| 5 | `ghostwriter-copyedit` | verified/revised draft, briefs, claim audit | `edited-draft.md`, `copyedit-report.md` | Standard by default |
| 6 | `ghostwriter-qa` | current task, this recipe, edited draft, reports, brand context, claims policy, metrics | `qa-report.md`, Final candidate status | Required before human sign-off |
| 7 | Human sign-off | exact QA-checked candidate, `qa-report.md` | `final.md` | Explicit authorized approval required |

## Verification rules
Light verification for simple evergreen product facts when `brand-context.md` and `claims-policy.md` are current. Standard verification for launches, availability, pricing, integrations, feature descriptions, benchmarks, customer outcomes, or competitor comparisons. Strict verification for regulated industries or legal/compliance-sensitive claims.

Follow the append-only verification history in `ghostwriter-verify.md`: preserve the initial audit and draft/source snapshots, give each later pass a new `claim-audit-NNN.md` filename, and record the exact report supporting the current candidate. Repairs, material copyedits, or changed supporting evidence require re-verification before QA accepts a verified status.

## Copyedit rules
Standard copyedit by default. Preserve CTA, offer terms, product names, disclaimers, and required legal wording.

## Editorial audit rules
Conditional. Use the three isolated lenses for long-form launch emails, complex offers, or high-stakes campaigns when the stream recipe requires them. Otherwise keep the standard verify and copyedit flow.

## QA gates

| Gate | Required? | Pass condition | Evidence or oracle | Failure route |
|---|---|---|---|---|
| Task completion | Yes | Every required atomic acceptance claim from the current task and this recipe passes | Task-completion ledger with artifact contents and identities, statuses, measured outputs, receipts, or stated review bases | Owning module or human decision |
| Brand context | Yes | Product facts, names, and offer language match `brand-context.md` | Candidate excerpts plus `brand-context.md` references | `ghostwriter-brand` or targeted revision |
| Claims policy | Yes | Product and outcome claims are allowed and properly qualified | Candidate claims plus policy and source references | `ghostwriter-verify` or targeted revision |
| Audience fit | Yes | Segment assumptions and CTA match `audience.md` or task | Candidate excerpts plus audience or task reference | targeted revision |
| Format | Yes | Subject line, preview text, body, CTA, and footer/disclaimer requirements match `format.md` or task | Candidate fields plus format or task reference | targeted revision |
| Verification status | Conditional | Required verification complete with no unresolved later pass | Exact current claim-audit report and its candidate/source identities | `ghostwriter-verify` |
| Copyedit status | Yes | Copyedit complete with no unresolved claim-change warnings | `copyedit-report.md` status and warning list | `ghostwriter-copyedit` or `ghostwriter-verify` |
| Metrics | Conditional | Subject/preheader/body limits measured when specified | Current `metrics.md` values and counted scope | update `metrics.md` |

## Final status rules
Passing task-completion, offer, CTA, claims, verification, copyedit, and QA gates produces Final candidate. Create `final.md` only after explicit human sign-off on the exact candidate. Do not waive pricing, legal, availability, safety, compliance, or human-sign-off blockers.

<!-- </artifact> -->
