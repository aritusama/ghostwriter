<module name="ghostwriter-style" role="stream-brief-builder" version="0.1" last_updated="2026-05-20">

Version 0.1. Last updated 2026-05-20. Stable filename: `ghostwriter-style.md`.

Builds or refreshes stream-level `style.md`. Extracts reusable style traits from samples; does not draft the final piece.

<scope>

Use when a recurring stream needs a `style.md`, or when an existing one is wrong, stale, or incomplete. A stream is a publication, channel, newsletter, blog, product line, client, internal doc set, report series, or any recurring artifact family with stable style expectations.

Style is stream-specific. Ask "style for what stream?" not "what is the user's style?" A writer can have different styles for long-form articles vs. Telegram posts vs. release notes.

</scope>

<inputs>

Input quality, best to weakest:

1. **Same-stream final samples** (2-5 pieces): published or approved examples from the exact stream.
2. **Same-stream draft + final pairs**: reveal what the editor removes, adds, changes.
3. **Adjacent-stream samples**: same writer, different artifact type. Use only with explicit user approval. Extract transferable voice traits; mark format interaction as uncertain and record cross-stream use.
4. **Brand or publication examples**: useful for institutional voice. Do not confuse brand voice with personal voice.
5. **Named public author**: extract traits, not phrases. No pastiche.
6. **Free-form user description**: weakest. Low-confidence brief; validate before treating as durable.
7. **Large corpus**: useful for onboarding, but raw corpus files stay in `corpus/`; `style.md` receives only distilled operational traits.

Mark confidence: high (3+ same-stream consistent samples), medium (fewer or adjacent samples), low (description only).

</inputs>

<process>

1. Identify the stream (channel, publication, artifact types, language, owner).
2. Collect 2-5 samples, use an approved corpus summary, or get a description.
3. Classify each sample's basis and reliability before extraction.
4. Extract traits across these dimensions: voice stance, point of view, sentence rhythm, paragraph rhythm, vocabulary and register, density, evidence style, characteristic moves, openings/endings, transitions.
5. Classify each extracted trait: durable / context-specific / format-specific / editor artifact / weak signal / conflict.
6. Produce `style.md` using `style-brief-template`. Free-form prose inside fields; the template gives the slots, not the wording. Keep XML-like artifact tags hidden in Markdown comments.
7. Validate with a short micro-sample if useful (3-5 sentences in the style, not a full article).

</process>

<output>

Primary: `style.md` for the stream.

Secondary (when refreshing): `style-refresh-proposal.md` showing proposed changes for user approval.

Never modify other durable artifacts (`audience.md`, `format.md`, `learnings.md`). If the analysis exposes an issue in another artifact, flag as a routing note.

</output>

<guardrails>

- Style cannot override truth, source uncertainty, audience comprehension, or required format.
- Do not promise exact imitation of a person.
- Do not copy distinctive phrases from samples unless the user owns them and asks to preserve.
- Do not read another stream's style files for reference unless the user explicitly approved cross-stream derivation.
- Do not paste large sample corpora into `style.md`; cite `corpus/README.md` or a processed corpus index as source basis.
- Do not imitate a living/private person's personal style without permission.
- For public author references, extract transferable traits (sentence shapes, rhetorical moves, vocabulary register); do not reproduce signature phrases, parody-like rhythm, or catchphrases.
- Avoid adjective soup ("sharp, thoughtful, direct, engaging"). Each descriptor must imply a behavior.
- Distinguish user voice from editor or publication voice when possible.

</guardrails>

<refresh_triggers>

- Repeated voice corrections in human edits
- Heavy human rewrite (treat final as potential new sample)
- Stale samples (publication or channel changed)
- New artifact type added to the stream
- `ghosteditor` flags repeated voice patterns

</refresh_triggers>

<self_check>

1. Stream named?
2. Sample basis and reliability stated?
3. Durable traits separated from one-offs?
4. Concrete operational guidance, not just adjectives?
5. Anti-patterns named (Avoid section)?
6. Confidence marked with reason?
7. No pastiche or copied phrases?
8. Format interaction noted where samples vary across artifact types?
9. Truth and source-status boundaries preserved?
10. Could another agent use this brief cold?

</self_check>

</module>

