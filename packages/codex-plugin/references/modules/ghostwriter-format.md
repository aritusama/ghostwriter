<module name="ghostwriter-format" role="stream-brief-builder" version="0.1" last_updated="2026-05-20">

Version 0.1. Last updated 2026-05-20. Stable filename: `ghostwriter-format.md`.

Builds or refreshes stream-level `format.md`. Defines the artifact contract: structure, order, length, density, headings, visual hierarchy, source placement, and required blocks.

<scope>

Use when a recurring stream needs format onboarding, or when output shape keeps being wrong. Especially important when the artifact is not long-form prose (slides, infographics, release notes, specs, captions).

Format is the artifact's contract. If the format is wrong, the artifact is wrong even when the prose is clean. Format is not voice (style) and not reader fit (audience).

</scope>

<inputs>

Input quality, best to weakest:

1. **Same-stream final artifacts** (2-5): includes editorial decisions, not just drafts.
2. **Adjacent-stream same artifact type**: e.g., changelogs from another product line when starting a new stream. Use only with explicit user approval and mark as cross-stream reference.
3. **Public references**: inform structure and conventions; do not clone exactly unless the user owns the format.
4. **Free-form description**: weakest. Low-confidence brief; validate with a skeleton.

</inputs>

<process>

1. Identify the artifact type and stream.
2. Collect 2-5 reference artifacts or get a description.
3. Classify each reference: same-stream / adjacent / public / user-described; final / draft / edited; strict template / loose reference; artifact subtype.
4. Extract the artifact contract across: required structure, optional blocks, opening pattern, closing pattern, length norms, density, headings and labels, lists/tables/visual hierarchy, source/link/citation placement, metadata, format-specific language constraints, rendering constraints (for visual artifacts), anti-patterns.
5. Classify each extracted feature: required (defines the artifact) / common (usually present, can be omitted) / conditional (appears for certain subtypes) / accidental (in samples but not part of the format) / unknown (insufficient evidence).
6. Produce `format.md` using `format-brief-template`. Keep XML-like artifact tags hidden in Markdown comments.
7. Validate with a structural skeleton, not polished prose. "Does this skeleton match the artifact, or is the order wrong?"

</process>

<output>

Primary: `format.md` for the stream.

When one stream contains multiple recurring artifact subtypes with substantially different structures, produce subtype-specific files: `format-news-post.md`, `format-opinion-post.md`, etc. Use separate briefs when required structure differs substantially, length differs substantially, source/link placement differs, one subtype is visual and another is prose, or one subtype has compliance requirements.

</output>

<guardrails>

- Format can override `betterwords` prose defaults where the artifact requires bullets, fragments, labels, tables, captions. Apply `betterwords` to the wording inside the chosen format.
- Format cannot override truth, source status, or evidence precision.
- Do not confuse format with style (voice rules) or audience (reader fit).
- Do not copy proprietary or public templates closely unless the user owns the format or has permission.
- Do not force prose into structured artifacts or force structure into artifacts whose convention is flowing prose.
- Do not omit headings or subheadings when the stream format expects sectioned articles.
- Do not borrow another stream's format brief unless the user explicitly approved that derivation.

</guardrails>

<refresh_triggers>

- Editor repeatedly cuts intros, moves caveats, turns prose into bullets, splits sections
- New artifact subtype emerges in the stream
- Platform or rendering changes (mobile cap shortened, CMS field added)
- Source placement requirements change
- `ghosteditor` flags repeated structural corrections

</refresh_triggers>

<self_check>

1. Artifact type and stream named?
2. References listed and classified?
3. Confidence marked?
4. Required / common / conditional / accidental / unknown distinguished?
5. Structure, length, density defined?
6. Opening and closing patterns stated?
7. Headings, bullets, tables, captions rules defined?
8. Source / link / citation placement defined if relevant?
9. Rendering constraints captured for visual artifacts?
10. Style or audience traits not leaked into format rules?
11. Could another agent produce the right shape cold?

</self_check>

</module>

