<module name="ghostwriter-qa" role="final-quality-gate" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-qa.md`.

Final quality gate for a piece. Checks task completion and the edited draft against required stream artifacts, piece artifacts, workflow recipe, measured constraints, duplication risk, and optional external QA signals. A passing machine QA produces a Final candidate. `final.md` requires explicit human sign-off on that exact candidate.

<scope>

Use after drafting, required editorial audits, consolidated rewrite, verification, and copyedit have run as required by the task or workflow recipe. This module decides whether the piece is a Final candidate, needs a targeted reroute, or is blocked. It finalizes only after human sign-off.

QA is not drafting, verification, or copyedit. It does not rewrite the piece by default. It produces `qa-report.md` and routes the piece back to the correct module when a gate fails.

</scope>

<inputs>

Required:
- current piece folder
- candidate final draft, usually `edited-draft.md`, `revised-draft.md`, or `draft.md`
- current task instruction
- stream identity

Strongly recommended:
- `stream-manifest.md`
- workflow recipe if one applies
- explicit completion claims or delivery summary from the producing session, if available
- `brand-context.md` if available
- `claims-policy.md` if available
- `style.md`
- `audience.md`
- `format.md`
- `learnings.md`
- `source-policy.md` if factual or source-backed
- `source-packet.md` if factual or source-backed
- `claim-audit.md` if verification ran
- `copyedit-report.md` if copyedit ran
- `craft-audit.md`, `domain-audit.md`, `skeptic-audit.md`, and `revision-brief.md` when the workflow requires independent editorial audits
- `metrics.md` when length matters

Required only for finalization:
- explicit human sign-off tied to the exact candidate file/version; include SHA-256 when available
- reviewer identity or role and sign-off date
- review basis
- for public creator-voice work, confirmation that the reviewer manually reviewed the exact candidate line by line

Optional external QA inputs:
- grammar or writing score report
- plagiarism or originality report
- accessibility/readability report
- platform preview findings
- legal/compliance review notes

</inputs>

<process>

1. Identify the candidate draft and the recipe or task requirements.
2. Decompose the current task, applicable workflow recipe, and any explicit completion claims into atomic acceptance claims. Each claim must state whether it is required and be narrow enough to evaluate independently.
3. Identify the evidence or oracle for each acceptance claim. Prefer exact artifact paths and contents, candidate or artifact hashes, recorded statuses, measured outputs, source receipts, command results, or human review records. A producing agent's statement remains unverified until direct evidence supports it.
4. Check each required acceptance claim against observed evidence. Use Pass or Fail when the evidence decides it. Use Blocked when a required claim has no usable oracle or required evidence is missing. For judgment-based claims, state the review basis instead of presenting the result as deterministic.
5. Check required artifacts exist for the selected workflow.
6. Check status gates:
   - required Craft, Domain, Skeptic, initial sibling claim audit, and consolidation complete against the same frozen draft, with the original reports and snapshots preserved?
   - consolidated rewrite complete, with no second structural rewrite?
   - verification required and complete for the current candidate and source packet, with the exact report identified separately from historical audit evidence and no unresolved later pass?
   - copyedit required and complete?
   - unresolved claim-change warnings?
   - metrics required and measured?
7. Run brand gate:
   - brand identity and positioning match `brand-context.md`
   - approved terminology used
   - banned terminology absent
   - boilerplate and naming rules followed
8. Run claims gate:
   - claims comply with `claims-policy.md`
   - source-bound claims are supported by the source packet or current source
   - forbidden, stale, unknown, or unqualified claims are absent
9. Run style/audience/format gate:
   - `style.md` applied without pastiche
   - `audience.md` matched explanation depth and assumptions
   - `format.md` structure and length requirements followed
10. Read the complete current Betterwords file and run an editorial review of the complete candidate. Recover omitted or truncated guidance before starting; reload it after context loss or version change when needed. Consider every rule under the task, format, severity, and precedence. Record the review basis and material findings, preserving justified exceptions. A condensed checklist, keyword scan, score, or reading attestation cannot establish editorial compliance.
11. Run duplication gate where previous pieces or samples are available:
   - direct reuse
   - near-quote
   - recycled paragraph shape
   - repeated conclusions, examples, or stock openings
12. Read external QA inputs if provided. Treat them as signals, not automatic truth.
13. Assign each gate Pass / Pass with qualifications / Fail / Not applicable / Blocked.
14. Route failures:
   - incomplete requested work -> the module or human action that owns the failed acceptance claim
   - factual or source issue -> `ghostwriter-verify` or `ghostwriter-sources`
   - language issue -> `ghostwriter-copyedit`
   - brand or claims artifact issue -> `ghostwriter-brand`
   - format issue -> `ghostwriter-format` or targeted revision
   - workflow issue -> `ghostwriter-workflow`
   - length issue -> count and revise
15. Route repairs through the workflow's existing rewrite, verify-copyedit, and human-decision limits. Do not create a separate automatic retry loop for task completion.
16. Produce `qa-report.md` using `qa-report-template`.
17. When required gates pass, mark the checked candidate `Final candidate`. Do not create `final.md` yet.
18. Create `final.md` only after an authorized human explicitly approves the exact candidate version and the sign-off, review basis, and any required public creator-voice line review are recorded in `qa-report.md`.
19. If the candidate changed after QA or sign-off, mark the sign-off stale. Re-run affected gates; material claim changes require re-verification before a new sign-off.

</process>

<outputs>

Primary:
- `qa-report.md`

Optional:
- task-completion ledger inside `qa-report.md`
- Final candidate status for the checked candidate when required gates pass
- `final.md` only when required gates pass and human sign-off is current
- targeted reroute note if a gate fails
- `metrics.md` update if counts were missing or stale

For stream work, save `qa-report.md` in the current piece folder. Do not leave final QA only in chat.

</outputs>

<gate_status_labels>

- **Pass**: gate cleared.
- **Pass with qualifications**: gate cleared with stated caveat or non-blocking risk.
- **Fail**: gate found a blocker that must be fixed before final.
- **Blocked**: gate cannot run because required input is missing.
- **Not applicable**: gate does not apply to this artifact.
- **Waived by user**: user explicitly waived a non-safety, non-truth gate.

</gate_status_labels>

<task_completion_policy>

Task completion answers whether the requested work and required workflow steps actually happened. It is separate from `ghostwriter-verify`, which checks factual claims inside the candidate against sources.

Rules:
- Build the acceptance claim list from the current task and applicable workflow recipe. Add explicit producing-agent completion claims when they are supplied in the handoff; do not scan a full session transcript by default.
- A Pass cites observed evidence. File existence proves only existence; inspect content, status, identity, or measured output when the claim requires more.
- Keep deterministic evidence separate from editorial judgment. A judgment-based claim records its review basis.
- A required claim with no usable oracle or missing evidence receives Blocked.
- When the platform supports session isolation, run task-completion QA in a fresh session with read-only access to the current task, recipe, exact candidate identity, and required artifacts. Treat prompt-only tool restrictions as advisory rather than a security boundary.
- QA reports and routes failures. It does not repair the candidate or add another retry loop.

</task_completion_policy>

<human_signoff_policy>

Human sign-off states:
- **Pending**: machine QA passed, but no authorized human has approved the exact candidate.
- **Approved**: an authorized human approved the exact candidate file/version recorded in `qa-report.md`.
- **Changes requested**: human review returned the candidate for revision.
- **Stale**: the candidate changed after approval or an affected verification/QA input changed.

Rules:
- Machine QA can produce only Final candidate.
- Silence, lack of edits, automated publication, or a model's approval does not count as human sign-off.
- Sign-off cannot waive truth, source, safety, legal, required-disclosure, or unresolved claim-change blockers.
- If a human edits the candidate, run the affected checks on that edited version before approval. Material claim changes require re-verification.
- For public creator-voice work, approval requires manual line review of the exact candidate and a recorded review basis.
- `final.md` must match the approved candidate exactly, except for mechanical serialization that does not change visible production text.

</human_signoff_policy>

<external_qa_policy>

External QA tools can help with grammar, writing quality, originality, plagiarism, AI-detection, accessibility, previews, and platform linting. They do not replace Ghostwriter verification, copyedit, or user approval.

Use external QA results as follows:
- Low grammar or writing score routes to copyedit.
- Originality or plagiarism concerns route to duplication, citation, and source review.
- AI-detection results may be recorded, but do not optimize the draft for detector evasion.
- Readability scores are advisory unless a workflow recipe defines a threshold.
- External reports must include tool name, date, input file, settings if known, and result summary.

</external_qa_policy>

<guardrails>

- Do not call a piece final if verification is required and incomplete.
- Do not call a piece final if copyedit is required and incomplete.
- Do not call a piece final without explicit, current human sign-off on the exact candidate.
- Do not infer sign-off from silence, publication status, or model approval.
- Do not record a public creator-voice approval without the review basis and manual line-review confirmation.
- Do not use AI-detection scores as a target for rewriting.
- Do not waive truth, source, legal, safety, or authorship-disclosure blockers.
- Do not let external QA override stronger local evidence.
- Do not mark requested work complete from a producing agent's statement alone.
- Do not treat file existence as proof of file contents, status, or candidate identity.
- Do not add a separate task-completion repair loop; use the workflow's existing limits.
- Do not rewrite silently during QA. Route fixes to the right module.
- Do not update durable stream artifacts based on QA findings without approval.

</guardrails>

<self_check>

1. Candidate draft identified?
2. Current task and applicable recipe decomposed into atomic acceptance claims?
3. Every required acceptance claim backed by observed evidence, a stated review basis, or an honest Blocked status?
4. Required workflow gates known?
5. Verification and copyedit status checked?
6. Brand context and claims policy checked where available?
7. Style, audience, and format checked?
8. Betterwords risks checked?
9. Duplication risk checked where relevant?
10. Metrics checked if length matters?
11. External QA recorded without overclaiming?
12. Gate statuses and routing decisions specific?
13. Passing machine QA resulted in Final candidate rather than `final.md`?
14. Human sign-off recorded against the exact candidate before `final.md` creation?
15. Candidate changes after QA or sign-off routed through affected checks?
16. Review basis recorded, including manual line-review confirmation for public creator-voice work?

</self_check>

</module>
