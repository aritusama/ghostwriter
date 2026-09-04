<!-- <artifact type="revision-brief" state="piece" version="0.1" last_updated="2026-09-05"> -->

Version 0.1. Last updated 2026-09-05. Stable filename: `revision-brief-template.md`.

Consolidates the three independent editorial lens audits and the claim audit, when required, into one instruction packet for one full rewrite.

<!-- <metadata> -->
<!-- <artifact_type>Revision brief</artifact_type> -->
<!-- <state_level>Piece</state_level> -->
<!-- <owner required="true">[User / team / publication / project]</owner> -->
<!-- <created required="true">[YYYY-MM-DD]</created> -->
<!-- <last_updated required="true">[YYYY-MM-DD]</last_updated> -->
<!-- <source_basis required="true">[Craft, Domain, Skeptic, and claim audits against the same frozen draft]</source_basis> -->
<!-- </metadata> -->

<!-- <update_rule> -->
## Update rule
Piece artifact. This brief governs one rewrite only. Do not promote its choices to stream rules without user approval.
<!-- </update_rule> -->

<!-- <applies_to required="true"> -->
## Frozen draft identity

- File: `[draft.md / other candidate]`
- Version or timestamp: `[stable identifier]`
- SHA-256: `[digest / unavailable]`
- Piece folder: `[path]`

<!-- </applies_to> -->

<!-- <audit_manifest required="true"> -->
## Audit manifest

| Audit | File | Draft identity matches? | Status |
|---|---|---|---|
| Craft | `craft-audit.md` | Yes / No | Findings ready / No material findings / Blocked |
| Domain | `domain-audit.md` | Yes / No | Findings ready / No material findings / Blocked |
| Skeptic | `skeptic-audit.md` | Yes / No | Findings ready / No material findings / Blocked |
| Claims | [exact initial sibling report path, usually `claim-audit.md`] / Not required | Yes / No / N/A | [verification status] |

<!-- </audit_manifest> -->

Retain the initial audit and its frozen draft/source snapshots. Later re-verification reports use new filenames and cannot replace this brief's historical evidence.

<!-- <required_changes required="true"> -->
## Required changes

| ID | Source findings | Location | Rewrite instruction | Protected constraint | Post-rewrite check |
|---|---|---|---|---|---|
| REV-01 | [CLAIM / CRAFT / DOMAIN / SKEPTIC IDs] | [location] | [single consolidated instruction] | [fact, quote, term, voice, or structure to preserve] | Re-verify / QA / human review |

All required claim fixes, truth blockers, safety issues, legal issues, and required disclosure corrections belong here.
<!-- </required_changes> -->

<!-- <optional_improvements required="false"> -->
## Optional improvements
[Useful changes that may be applied if they do not conflict with required work or distort the piece.]
<!-- </optional_improvements> -->

<!-- <conflicts_and_decisions required="false"> -->
## Conflicts and decisions

| Conflict | Findings involved | Governing precedence | Decision or human question |
|---|---|---|---|
| [conflict] | [IDs] | [truth / task / claims / brand / format / audience / style] | [decision / question] |

<!-- </conflicts_and_decisions> -->

<!-- <protected_elements required="true"> -->
## Protected elements
[Claims, caveats, quotations, terminology, structure, voice, examples, and useful passages the rewrite must preserve.]
<!-- </protected_elements> -->

<!-- <do_not_change required="false"> -->
## Do not change
[Explicit exclusions from the rewrite.]
<!-- </do_not_change> -->

<!-- <rewrite_contract required="true"> -->
## One-rewrite contract

- Perform one full rewrite from the frozen draft using this brief.
- Do not rewrite separately for each audit.
- Do not add facts, examples, quotations, or claims absent from approved inputs.
- Preserve source uncertainty and every protected element.
- Produce `revised-draft.md`.
- Re-verify the revised draft when factual claims were changed or repaired.
- After this rewrite, copyedit is bounded to a light line pass. A second structural rewrite requires a human decision.

<!-- </rewrite_contract> -->

<!-- <status required="true"> -->
## Status
Ready for one rewrite / Needs human decision / Blocked.
<!-- </status> -->

<!-- </artifact> -->
