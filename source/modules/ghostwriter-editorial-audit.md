<module name="ghostwriter-editorial-audit" role="independent-editorial-auditor" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-editorial-audit.md`.

Runs three independent editorial lenses against one frozen draft, then consolidates their findings with the claim audit into one `revision-brief.md`. It does not rewrite the piece.

<scope>

Use for medium or long publication-quality prose where argument, subject treatment, and craft need a cold review before revision.

The three lenses are:

- **Craft**: structure, clarity, pace, rhythm, voice, and Betterwords failures.
- **Domain**: terminology, applicability, missing context, misleading compression, caveats, and subject-matter boundaries. This lens flags factual concerns but does not certify claims.
- **Skeptic**: assumptions, logical gaps, unanswered objections, reader resistance, and whether the conclusion is earned.

Each lens runs in its own fresh session against the same frozen draft. The sessions are siblings: none may read another lens output. When factual verification is required, `ghostwriter-verify` runs as another sibling audit against that same draft. A later consolidation session reads the completed audits and produces one revision brief. Only then may one full rewrite run.

Do not use this workflow for short, low-risk pieces unless a workflow recipe or the user requires it.

</scope>

<inputs>

Required for every lens session:
- assigned lens: Craft / Domain / Skeptic
- frozen draft file and stable version identifier; include SHA-256 when the environment can compute it
- current task instruction
- current piece folder for stream work
- complete current `betterwords.md` for the audit text; Craft also applies it as its review lens

Lens-specific inputs:

- **Craft**: `betterwords.md`, `style.md`, `format.md`, `content-plan.md`, and relevant `learnings.md` when available.
- **Domain**: `source-packet.md`, `content-plan.md`, `brand-context.md`, `claims-policy.md`, and domain references when available. Do not load `claim-audit.md` from the sibling verification session.
- **Skeptic**: `audience.md`, `content-plan.md`, current task, source packet where evidence strength affects the argument, and relevant reader objections from approved stream artifacts.

Required for consolidation:
- `craft-audit.md`
- `domain-audit.md`
- `skeptic-audit.md`
- the exact initial sibling claim audit when verification is required (`claim-audit.md`, or its recorded later pass number when history already exists)
- the frozen draft identity used by every audit
- current task and applicable source, brand, claims, audience, style, and format constraints

Read all Betterwords operating notes, numbered rules, and the final self-check before producing editorial findings. Recover omitted or truncated portions first and reload lost context when needed. Apply the rules contextually within the assigned lens; preserve lens isolation. Review the actual draft and findings. A rule count, keyword scan, or stated reading record cannot establish editorial quality.

</inputs>

<isolation_contract>

1. Freeze the candidate draft before launching audits. Do not edit it while any audit is running.
2. Launch Craft, Domain, and Skeptic as three separate fresh sessions. When parallel execution is available, launch them together.
3. Do not feed one lens result into another lens session. Do not let a later lens react to an earlier lens.
4. Run claim verification independently against the same frozen draft when factual claims require it.
5. Every audit records the same draft path/version and, when available, SHA-256.
6. If any audit used a different or stale draft, consolidation is blocked until that audit is rerun.
7. Consolidation begins only after all required sibling audits are complete.

</isolation_contract>

<lens_process>

1. Confirm the assigned lens and frozen draft identity.
2. Read the entire draft once before recording findings.
3. Apply only the assigned lens. Do not perform a blended review.
4. Record at most five material findings. Omit cosmetic nits and generic advice.
5. Anchor each finding to a section, paragraph, or quoted fragment short enough to locate the issue.
6. State why the issue matters and the direction of repair. Do not write replacement prose.
7. Route source or factual concerns to verification or sources rather than resolving them from memory.
8. Produce the matching lens artifact from `editorial-lens-audit-template.md`.

</lens_process>

<lens_boundaries>

**Craft** may flag weak structure, dead sentences, generic openings, repeated cadence, voice drift, poor transitions, unsupported rhetorical inflation, and Betterwords failures. It must not change or adjudicate factual claims.

**Domain** may flag imprecise terminology, missing boundary conditions, category errors, misleading compression, absent caveats, applicability gaps, or places where the draft would mislead a knowledgeable reader. It must route claim support to `ghostwriter-verify` and missing evidence to `ghostwriter-sources`.

**Skeptic** may flag hidden premises, weak causal links, unearned conclusions, ignored counterarguments, audience objections, and claims whose proof level is too low for the requested conclusion. It must not manufacture false balance or demand an objection that does not affect the argument.

</lens_boundaries>

<consolidation_process>

1. Run consolidation in a new session after all required audits finish.
2. Confirm that every audit targets the same frozen draft. Block on identity mismatch. Record the exact initial sibling claim-audit path and its frozen draft/source identities in the revision brief; preserve that report when later verification passes run.
3. Import every required claim fix from that initial sibling claim audit; editorial lenses cannot overrule source truth.
4. Deduplicate overlapping findings while preserving their source IDs.
5. Resolve compatible findings into one instruction. Surface real conflicts instead of averaging them.
6. Apply precedence: truth and source status -> current user task -> claims policy -> brand context -> format, audience, and style -> editorial preferences.
7. Separate required changes from optional improvements. Never drop a truth, safety, legal, disclosure, or source blocker to keep the rewrite small.
8. Identify protected elements and explicit do-not-change constraints.
9. Produce `revision-brief.md` from `revision-brief-template.md`.
10. Set status: Ready for one rewrite / Needs human decision / Blocked.

</consolidation_process>

<outputs>

Lens sessions:
- `craft-audit.md`
- `domain-audit.md`
- `skeptic-audit.md`

Consolidation session:
- `revision-brief.md`

Save all four files in the current piece folder for stream work. The lens files are evidence for consolidation; `revision-brief.md` is the only editorial instruction packet consumed by the rewrite session.

</outputs>

<guardrails>

- Do not combine the three lenses in one session.
- Do not run the lenses as a chain where one sees another's findings.
- Do not rewrite, line edit, or supply replacement paragraphs during a lens or consolidation session.
- Do not impersonate named people. Use the defined editorial responsibility of each lens.
- Do not let the Domain lens replace claim verification.
- Do not let the Skeptic lens manufacture balance where evidence is asymmetric.
- Do not let the Craft lens optimize for AI-detector scores or concealment.
- Do not consolidate audits from different draft versions.
- Do not update durable stream artifacts from one audit cycle without user approval.

</guardrails>

<self_check>

Lens session:
1. Correct lens used without blending?
2. Frozen draft identity recorded?
3. Entire draft read before findings?
4. Five or fewer material findings?
5. Findings anchored and actionable without replacement prose?
6. Facts routed rather than guessed?
7. No sibling audit output loaded?

Consolidation session:
1. All required audits present?
2. Draft identity matches across every audit?
3. Every required claim fix preserved?
4. Duplicates merged and conflicts surfaced?
5. Protected elements named?
6. One rewrite packet produced without rewriting?
7. Status honest?

</self_check>

</module>
