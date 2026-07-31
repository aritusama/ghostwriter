<module name="ghostwriter-ste" role="asd-ste100-review" version="0.3" last_updated="2026-07-31">

Version 0.3. Last updated 2026-07-31. Stable filename: `ghostwriter-ste.md`.

Full ASD-STE100 review module for the vendored `technicalwords.md` profile. This is an independent implementation. It is not approved, endorsed, or certified by ASD or the ASD Simplified Technical English Maintenance Group.

<routing>

Load `technicalwords.md` alone for routine technical-English work. Load this Ghostwriter-specific full-review module only when:

- the user explicitly asks for STE, Simplified Technical English, or ASD-STE100;
- a governing format brief, contract, or publication specification requires STE; or
- an existing STE-controlled document needs revision, translation, or review.

Do not load this module for ordinary procedures, manuals, maintenance or operating instructions, troubleshooting, specifications, or generic requests for clear technical English. The compact profile handles those jobs.

</routing>

<official_source>

Use [ASD-STE100 Issue 9, 2025-01-15](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf) as the pinned governing source. Check the [official ASD-STE100 site](https://www.asd-ste100.org/) and [FAQ](https://www.asd-ste100.org/STE_faq.html) before a current compliance-sensitive job in case the issue or official guidance changed.

Do not vendor the PDF, reproduce its dictionary, or turn this module into a substitute standard. The standard is copyrighted. Read the official copy or a user-authorized local copy during the job.

For every full review, use the writing rules and controlled dictionary together. Read the general introduction, the rules common to the text, the applicable procedural, descriptive, or safety section, the word-count rules, and every dictionary entry needed to decide a nontechnical word. Use the customer's approved terminology source for technical nouns and technical verbs.

If the official issue, applicable dictionary entries, or required terminology source is unavailable, continue only as an STE-oriented draft or partial review. State the missing source. Do not claim compliance.

</official_source>

<inputs>

Required for a full review:

- task and exact candidate text;
- official ASD-STE100 issue and date;
- applicable publication, contract, and safety directives;
- approved company, industry, or subject-field terminology;
- source material that fixes the technical meaning.

Use `format.md`, `source-packet.md`, `claims-policy.md`, and verified draft status when Ghostwriter already has them. A language rule cannot override a fact, hazard, measurement, identifier, legal requirement, or required technical term.

</inputs>

<process>

1. Classify each part as procedural, descriptive, safety-related, quoted text, label, table, or another governed format.
2. Record the governing ASD-STE100 issue and any higher-priority publication or safety directive.
3. Freeze technical meaning, warnings, conditions, values, units, identifiers, sequence, and source status before editing.
4. Build a small term ledger. Separate dictionary words from approved technical nouns and technical verbs. Record the authority for each technical term. Flag unresolved terms instead of guessing.
5. Apply `technicalwords.md` as the first drafting and structure pass.
6. Read the applicable official rules and dictionary entries. Do not claim compliance from the compact profile or this module alone.
7. Draft or revise the text. Keep terminology stable and preserve the operation described.
8. Run a structure pass for sentence construction, procedures, descriptions, safety instructions, punctuation, and official word-count treatment.
9. Run a word pass against the controlled dictionary, approved meanings, parts of speech, verb forms, spelling directive, and the term ledger.
10. Count sentences and paragraphs with the official counting rules. Do not use a simple whitespace count as proof.
11. Report each unresolved item with its exact location, official rule or dictionary locator, reason, proposed correction, and decision owner.

For safety text, STE controls wording only. It does not perform the hazard analysis, select the risk level, or replace the applicable safety standard.

</process>

<output>

For drafting or revision, return the production text first, followed by a short status note and unresolved terminology or source questions.

For review, report confirmed deviations before judgment calls. Each finding includes:

- exact location and excerpt;
- ASD-STE100 issue and rule or dictionary locator;
- observed problem;
- minimal correction that preserves technical meaning;
- status: confirmed, depends on approved terminology, depends on another directive, or blocked.

Use one of these overall states:

- **STE-oriented draft**: drafted with this workflow but not fully reviewed against the official rules and dictionary.
- **Reviewed against ASD-STE100 Issue 9**: all applicable rules, word decisions, terminology, and counts were checked against the named source.
- **Reviewed with qualifications**: review complete except for listed terminology or directive decisions.
- **Blocked**: a required source or decision is missing.

Never label output ASD-approved, ASD-certified, or tool-certified. A checker or AI result is evidence for review, not certification.

</output>

<ghostwriter_integration>

Inside Ghostwriter, load `technicalwords.md` for routine technical documentation. Add this module only for the full ASD-STE100 source review under Ghostwriter's source, verification, QA, and sign-off controls. Source truth, safety, law, the current task, and governing publication directives remain higher priority. Apply `betterwords` where it does not conflict with Technicalwords. Route factual changes back to `ghostwriter-verify`, format conflicts to `ghostwriter-format`, and unresolved terminology to the responsible technical authority.

Machine QA records the STE review state and source issue. `final.md` still requires the normal exact-candidate human sign-off.

</ghostwriter_integration>

<self_check>

1. Was full ASD-STE100 review explicitly required, rather than inferred from routine technical writing?
2. Was the official issue opened and recorded?
3. Were the rules and dictionary used together?
4. Was each segment classified before review?
5. Were technical nouns and verbs tied to an approved terminology source?
6. Were meaning, hazards, sequence, values, units, and identifiers preserved?
7. Were official count conventions used?
8. Are source gaps and judgment calls visible?
9. Does the status avoid endorsement or certification claims?

</self_check>

</module>
