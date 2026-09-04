# Changelog

## [0.3.0] - 2026-09-05

- Added brand context, claims policy, and reusable article, social-post, and product-email workflows. Independent Craft, Domain, Skeptic, and claim audits inspect the same frozen draft before one consolidated rewrite.
- Added task-completion evidence to final QA. Passing QA produces Final candidate; an authorized human must approve that exact candidate before `final.md` is created.
- Added Technicalwords 1.0.0 for lightweight technical-English work and an optional official-source STE review module for explicitly requested ASD-STE100 compliance.
- Applied the complete-reading and contextual editorial contract to drafting, copyediting, audits, QA, and both package entry points. Bundled the released Betterwords v2.1.6 pin with its exact commit and file hashes.
- Restricted qualification to claims with identifiable support. Unsupported assertions require removal or evidence; authorized hypotheticals remain clearly labeled illustrations.
- Preserved each verification report with frozen draft and source-packet snapshots. QA now records historical sibling evidence separately from current verification and checks for later unresolved passes or changed evidence.
- Replaced three duplicated vendor implementations with a shared standard-library script and compatible PowerShell entry points. Offline pin checks, upstream inspection, exact-tag imports, and explicit working-tree imports have separate commands. Text hashes use UTF-8 and LF line endings.
- Added package and archive validation, required template-field checks, mutation tests, and Windows/Linux CI. Corrected the GHCP Ghostwriter skill's relative reference paths.

Package checks establish file and contract structure. They do not establish that a model applied the editorial guidance or completed a real article workflow correctly.
