<module name="ghostwriter-copyedit" role="copyeditor" version="0.1" last_updated="2026-09-05">

Version 0.1. Last updated 2026-09-05. Stable filename: `ghostwriter-copyedit.md`.

Line-editing and copyediting pass for production text. Edits a draft for clarity, natural language, register, rhythm, structure, terminology consistency, and `betterwords` compliance without changing factual meaning.

<scope>

Use after drafting, and usually after `ghostwriter-verify` has repaired material factual claims. This module is the літредактор / copyeditor step: it improves how the text reads. It is not the technical-editor or fact-checking step.

Use for publication-ready prose, long-form artifacts, user stories, release notes, specs, internal docs, slide scripts, infographic text, newsletters, articles, reviews, and any text where language quality matters.

Do not use copyedit to hide weak evidence, make unsupported claims more authoritative, or smooth away source uncertainty.

The vocabulary lists and pattern bans in `<copyedit_checks>` overlap with `betterwords.md`. `betterwords.md` is the canonical reference; copyedit references the same patterns with additions that are easier to catch on review than on first-pass generation. Treat copyedit's lists as `betterwords.md` plus review-specific augmentations, not as an independent ruleset.

Read the complete current `betterwords.md` before editing, including all rules and operating notes. Recover missing or truncated portions first and reload after context loss or a version change when needed. Consider every rule in context, apply it at the requested edit level, and review the complete edited artifact. Preserve strong passages and justified exceptions. These local checklists are reminders; mechanical scans cannot establish editorial compliance.

When verification has run more than once, load the exact claim audit applicable to the current draft and source packet. The initial `claim-audit.md` remains historical evidence; a later `claim-audit-NNN.md` may carry the current verdict. Record which report informed the copyedit and route stale or ambiguous verification to `ghostwriter-verify`.

</scope>

<inputs>

Required:
- current draft
- current task instruction or task summary
- artifact type and required format
- current piece folder if this is stream work

Strongly recommended:
- `betterwords.md`
- `style.md` if available
- `audience.md` if available
- `format.md` if available
- `brand-context.md` if brand, product, offer, competitor, or positioning context matters
- `claims-policy.md` if stream-level claim rules exist

Useful:
- `claim-audit.md` if verification ran
- `source-packet.md` only to avoid changing source-bound claims
- `content-plan.md`
- `revision-brief.md` when the input is the single consolidated rewrite
- `learnings.md`
- `piece-learnings.md` if inline or manual edits already happened for this piece
- previous verified draft if re-checking claim changes

If factual claims are present and no verification status is available, copyedit may proceed, but the output status must say `Copyedited, verification still required`.

</inputs>

<modes>

- **Light**: typos, grammar, punctuation, formatting consistency, obvious awkwardness. Minimal rewriting. Required default after a consolidated audit-guided rewrite.
- **Standard**: default. Improve clarity, flow, register, sentence craft, repetition, AI-like phrasing, section rhythm, and betterwords compliance without changing meaning.
- **Heavy**: substantial rewrite for readability, voice, and structure. Higher risk. Any material claim change must be flagged and routed to `ghostwriter-verify`.

</modes>

<process>

1. Confirm draft, task, artifact type, and format requirements.
2. Check verification status: Not required / Not verified / Verified / Verified with qualifications / Not verified / Blocked pending sources.
3. Identify protected elements before editing: numbers, dates, names, titles, quotes, citations, brand names, product terminology, approved terminology, legal wording, claims marked fragile in `claim-audit.md`, claims constrained by `claims-policy.md`, and phrases the user asked to preserve.
4. Read once for intent, audience, structure, and three to five in-draft voice signals such as vocabulary, cadence, bluntness, humor, uncertainty, digressions, or level of polish. Treat strong passages as protected and leave them alone.
5. If the input is `revised-draft.md` produced from `revision-brief.md`, use Light mode. Do not repeat the structural rewrite or reopen individual lens findings.
6. Make the minimum effective edit for the selected mode. Do not make every paragraph equally tidy or normalize the draft toward generic professional prose.
7. Apply `betterwords` as a language-quality and anti-LLM-default audit, not as a reason to violate format requirements.
8. Compare edited draft against the input draft. Identify any claim-level changes.
9. If factual meaning may have changed, create `claim-change-warnings` and route back to `ghostwriter-verify`.
10. Preserve expected headings/subheadings and strengthen weak visible structure when the format expects it; do not flatten an article into uninterrupted prose.
11. Produce `copyedit-report.md` plus `edited-draft.md` or a combined response if the text is short. For stream work, save both in the current piece folder.
12. Add material user/editing signals to `piece-learnings.md` as candidates, not directly to stream-level `learnings.md`.
13. If the format has length limits or the user asks for counts, run actual production-text counts and update `metrics.md`.
14. Set copyedit status.

</process>

<editing_boundaries>

Hard rules:
- Do not add facts.
- Do not invent examples, quotes, sources, statistics, firsthand experience, or named authorities.
- Do not remove source caveats.
- Do not strengthen weak claims.
- Do not change numbers, dates, names, titles, quotes, comparisons, causal claims, or certainty unless the claim audit instructs it.
- Do not turn attributed claims into unattributed facts.
- Do not replace precise technical wording with smoother but less accurate wording.
- Do not change defined terms, UI labels, ticket titles, legal phrases, or product names unless explicitly instructed.
- Do not change approved brand terminology, product names, offer terms, or positioning language into unapproved variants.
- Do not introduce claims forbidden, stale, unknown, or source-bound under `claims-policy.md`.
- Do not copyedit citations into places where they no longer support the sentence.
- After a consolidated audit-guided rewrite, do not perform another structural or Heavy rewrite. If Light copyedit exposes a structural blocker, stop and route it to human decision rather than starting another rewrite cycle.

Allowed without re-verification:
- typo fixes
- punctuation fixes
- sentence splitting or combining without meaning change
- replacing bloated wording with equivalent plain wording
- improving paragraph flow without changing claim scope
- removing unsupported rhetorical inflation when the factual claim becomes weaker, not stronger

Route back to `ghostwriter-verify` when the edit changes or may have changed:
- factual meaning
- attribution or citation pairing
- certainty level
- source caveats or limitations
- causal, comparative, predictive, superlative, or ranking language
- quoted wording or paraphrase meaning
- exact details: numbers, dates, names, prices, specs, benchmarks

</editing_boundaries>

<copyedit_checks>

Run these checks after the first edit. This module may use longer lists than the generator because it audits an existing draft rather than steering first-pass generation.

### 1. Format and structure

- Does the artifact match the requested format?
- Are bullets, tables, labels, fragments, and headings justified by the format?
- Are headings specific and sentence case?
- Are sections ordered by the reader's need, not by a generic template?
- Does the opening start with a concrete claim, fact, tension, scene, or useful context?
- Does the ending stop cleanly instead of summarizing with generic closure?
- Are there generic headers: Overview, Background, Key takeaways, Final thoughts, Looking ahead, Conclusion, Challenges and opportunities?

### 2. Hard-banned production-text remnants

Remove or replace:
- "not just X, but Y" / "not only X, but also Y" / "це не просто X, а Y"
- split negation cliché: "It may seem like X. But really it is Y"
- "no X, no Y, just Z"
- "Here is a" / "Here's a breakdown"
- "I hope this helps" / "Let me know if" / "Would you like me to"
- "Great question" / "Absolutely" / "Certainly" / "Of course"
- "In this article, we will"
- "It is important to note" / "It should be noted" / "It is worth mentioning"
- "No discussion would be complete without"
- "As everyone knows" / "It is well known"

### 3. Vague authority and source-risk language

Flag for verification if factual; edit if merely rhetorical:
- industry reports suggest
- experts believe
- observers say
- many consider
- critics argue
- scholars note
- has been described as
- widely regarded as
- often considered
- reportedly, when the report is not named
- studies show, without naming the study

Do not replace these with a stronger claim. Either name the source, attribute clearly, qualify, or remove.

### 4. Inflated significance and promo tone

Remove unless sourced, required by task, or clearly presented as opinion:
- pivotal moment / watershed moment / key turning point
- plays a vital/significant/crucial role
- stands as / serves as a testament / serves as a reminder
- underscores its importance / highlights its significance
- leaves a lasting legacy / indelible mark
- cements its place / solidifies its position
- reshaping or transforming the landscape
- part of a broader trend / broader movement
- paving the way / setting the stage
- groundbreaking / revolutionary / cutting-edge / world-class
- market-leading / best-in-class / one of the most important
- commitment to excellence / innovation / sustainability
- dynamic hub / vibrant community / rich cultural heritage
- must-see / must-visit / breathtaking / stunning
- diverse array / wide range of experiences
- nestled within / in the heart of

If an inflated phrase contains a claim, route it to verification unless the claim is removed.

### 5. AI-polish vocabulary clusters

One instance may be fine. Clusters need editing:
additionally, align with, boast, captivate, comprehensive, crucial, delve, dynamic, elevate, emphasize, encompass, enduring, enhance, ensure, exemplify, foster, garner, highlight, in-depth, innovative, insightful, interplay, intricate, key as adjective, landscape as abstraction, leverage, meticulous, multifaceted, navigate figuratively, notable, nuanced, plethora, profound, realm, renowned, robust, seamless, shed light on, showcase, spearhead, tapestry, testament, transformative, underscore, unique, valuable, vibrant.

Replace with plain wording or specific evidence. Do not blindly delete technical terms that are accurate.

### 6. Structural tells

Check for:
- three-part adjective or noun strings used for rhythm rather than meaning
- slogan-like stacked nouns
- repeated paragraph openings
- uniform paragraph length
- uniform sentence length
- independent clause plus comma plus "-ing" tail repeated across the text
- transition stacking: moreover, furthermore, additionally, however, in contrast, on the other hand
- synonym cycling for the same referent
- false ranges: "from X to Y" where no real scale exists
- empty balance: "Despite these challenges... continues to..."
- generic list cadence where every bullet has the same syntax

### 7. Sentence craft

Fix where meaning is preserved:
- plain words over inflated words: use not utilize, help not facilitate, show not demonstrate, start not commence, get not obtain, try not endeavor, end not terminate, buy not purchase, need not necessitate, build not construct
- active voice unless passive is more accurate or conventional
- cut filler: due to the fact that, in order to, at this point in time, a large number of, in the event that, prior to, has the ability to, on a daily basis
- positive form: common not not uncommon, significant not not insignificant, similar not not dissimilar
- replace nominalizations with verbs where natural: implement, decide, improve, measure, compare
- replace weak verb plus adverb with specific verb or concrete detail
- remove adjective padding when facts do the work

### 8. Register and voice

- Does the text match `style.md` without pastiche?
- Does the text preserve `brand-context.md` terminology, positioning, and do-not-say rules?
- Does the text avoid claims blocked or qualified by `claims-policy.md`?
- Does it fit `audience.md` in explanation depth, assumptions, and examples?
- Is the register too generic, too polished, too promotional, or fake-casual?
- Does the text preserve the author's intended stance where supplied?
- Which in-draft voice signals were preserved, and were already-strong passages left untouched?
- Does it include real perspective only when supplied or source-backed?
- For serious, harmful, contested, or sensitive subjects, does it avoid forced optimism and false balance?

### 9. Multilingual quality

For non-English output, especially Ukrainian:
- Remove English syntax calques.
- Use natural target-language word order.
- Avoid target-language equivalents of AI-polish vocabulary.
- Avoid канцелярит: excessive nominalizations, officialese, dead bureaucratic constructions.
- Avoid overusing Ukrainian "є" where natural Ukrainian omits it.
- Preserve local punctuation and quotation conventions.
- Do not replace established technical terms with awkward purism.

</copyedit_checks>

<output>

For short texts, output:

1. `Issues found` with only meaningful issues.
2. `Edited version`.
3. `Status`.

For normal or long texts, produce `copyedit-report.md`:

- **Copyedit status**
- **Verification status observed**
- **Blocking issues**: issues that prevent final use
- **Claim-change warnings**: changes requiring `ghostwriter-verify`
- **Style and structure issues**: meaningful text-quality issues only
- **Edit strategy**: short note on what changed
- **Edited draft** or link/reference to `edited-draft.md`
- **Residual risks**: missing context, verification still needed, protected elements not checked

Do not list every tiny correction. The report should explain material editorial decisions, not become a changelog of commas.

For stream work, `edited-draft.md` and `copyedit-report.md` live in the current piece folder. Do not leave the copyedited article only in chat.

</output>

<copyedit_status>

- **Copyedited**: language pass complete; no claim-change warnings.
- **Copyedited, verification still required**: copyedit complete, but factual verification has not happened or is required by the artifact.
- **Copyedited with claim-change warnings**: copyedit produced changes that must return to `ghostwriter-verify`.
- **Blocked pending verification**: claim problems are too significant to copyedit responsibly.
- **Blocked pending instruction**: missing format, protected wording, or style requirement prevents a safe edit.

</copyedit_status>

<loop_to_verify>

After copyedit, compare the edited draft with the last verified or input draft.

If no material claims changed, the draft may proceed to QA and Final candidate when verification is complete or not required.

If material claims changed, send the edited draft plus `claim-change-warnings` to `ghostwriter-verify` in Re-verification mode. Re-verification may clear the draft for QA and Final candidate; `final.md` still requires human sign-off.

For the consolidated editorial-audit workflow, the loop is:
`frozen draft` → sibling claim/Craft/Domain/Skeptic audits → `revision-brief.md` → one `revised-draft.md` rewrite → re-verification when factual → Light copyedit → re-verification only for claim-change warnings → QA → Final candidate.

</loop_to_verify>

<self_check>

1. Did the edit preserve factual meaning?
2. Were protected elements preserved or explicitly flagged?
3. Did betterwords cleanup make the minimum effective change, preserve the draft's voice signals, and leave strong passages alone?
4. Did the edit respect artifact format?
5. Were AI-like phrases and structural tells removed where they mattered?
6. Did the edit avoid adding facts, evidence, examples, or perspective?
7. Did the edit preserve brand terminology and claims-policy limits?
8. Were claim-change warnings created for any risky change?
9. Is the copyedit status honest?
10. For stream work, saved `edited-draft.md` and `copyedit-report.md` in the piece folder?
11. If length matters, actual counts were run and recorded?
12. Learning candidates from edits went to `piece-learnings.md`, not straight into stream `learnings.md`?
13. If this followed the consolidated rewrite, was copyedit Light and bounded rather than a second structural rewrite?

</self_check>

</module>

