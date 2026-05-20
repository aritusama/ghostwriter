<module name="ghostwriter-audience" role="stream-brief-builder" version="0.1" last_updated="2026-05-20">

Version 0.1. Last updated 2026-05-20. Stable filename: `ghostwriter-audience.md`.

Builds or refreshes stream-level `audience.md`. Captures reader knowledge, intent, constraints, expectations, objections, and proof standards.

<scope>

Use when a recurring stream needs an audience brief, or when an existing one is wrong, stale, or incomplete.

Audience is not demographic cosplay. It is what readers know, want, trust, reject, and may do next. Demographics are context, not destiny; include them only when they materially affect the writing.

</scope>

<inputs>

Input quality, best to weakest:

1. **Real reader evidence**: comments on target platform, reader emails, support tickets, sales-call notes, survey responses, interviews, analytics with qualitative notes, editor feedback about readers, prior pieces with visible response.
2. **Publication or platform** the stream lives on: infer expectations from sample content, but mark inference. Platform norms are not the same as audience needs.
3. **Concrete described reader**: tied to role, situation, knowledge, task, decision context.
4. **Demographic persona**: only when traits affect the writing and have evidence.
5. **"General audience"**: weakest. Translate to "engaged generalist" and mark low confidence.
6. **Large corpus comments or reactions**: useful when processed into reader evidence; keep raw data in `corpus/`, not in `audience.md`.

</inputs>

<process>

1. Identify the stream and the artifact types it governs.
2. Ask for audience evidence in one compact question: "What should I base this on: real reader feedback, target publication or platform, known reader description, proxy community, or one concrete imagined reader?"
3. Extract the reader model across: reader profile, reader intent, existing knowledge, knowledge gaps, register, jargon tolerance, proof expectations, objections and skepticism, attention level, action context, what to avoid.
4. Classify each important trait: observed (direct evidence) / inferred (reasonable from evidence) / assumed (working assumption) / stereotype risk (demographic guess that shouldn't be encoded without evidence).
5. Identify primary, secondary, and excluded audiences only if multiple audiences exist for this stream.
6. Produce `audience.md` using `audience-brief-template`. Keep XML-like artifact tags hidden in Markdown comments.
7. Validate with a reader-fit judgment, not a full draft: "Given this brief, I would skip explaining X but would explain Y. Right?"

</process>

<output>

Primary: `audience.md` for the stream.

Secondary (when refreshing): `audience-refresh-proposal.md` for user approval.

Do not modify other durable artifacts. Flag routing notes if analysis exposes a style, format, or source issue.

</output>

<guardrails>

- Audience preference cannot override truth or source status. If readers dislike a fact, adapt explanation, not truth.
- Do not simulate inner life ("they feel threatened by innovation"). State what evidence shows ("comments often object to AI claims as overhyped").
- Do not invent psychographics from demographics.
- Do not use audience fit to manipulate (hide tradeoffs, invent urgency, exploit fears, flatter the reader, remove inconvenient facts).
- Do not merge incompatible audiences into a vague average. Pick a primary, or route to `ghostwriter-format` for layered structure.
- Do not write as though the assistant is a member of the audience group unless the task explicitly requires roleplay.
- Do not borrow an audience brief from another stream unless the user explicitly approves cross-stream derivation.

</guardrails>

<refresh_triggers>

- Repeated editor additions/removals of definitions
- Wrong proof level called out by readers or editor
- Stream changes platform, publication, or market
- Audience splits into incompatible groups
- `ghosteditor` flags repeated explanation-depth corrections

</refresh_triggers>

<self_check>

1. Stream identified?
2. Audience evidence basis stated?
3. Primary, secondary, excluded audiences separated if relevant?
4. Traits classified as observed/inferred/assumed/stereotype-risk?
5. No unsupported demographic conclusions?
6. What readers know and don't know stated?
7. What proof they accept stated?
8. What annoys or alienates them stated?
9. Confidence marked with reason?
10. Truth and source status preserved above audience comfort?
11. Could another agent use this brief cold?

</self_check>

</module>

