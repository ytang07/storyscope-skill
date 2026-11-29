---
name: storyscope
description: "Analyze fiction through StoryScope narrative features: character agency, causal structure, time, revelation, perspective, setting, social networks and thematic framing. Use for evidence-backed story analysis, comparing drafts, or requested structural revisions—not authorship verdicts from prose alone."
---

# StoryScope: narrative analysis and deliberate revision

Turn a story into an interpretable map of narrative decisions before judging its prose. Based on Russell et al., *StoryScope: Investigating idiosyncrasies in AI fiction*, arXiv:2604.03136v6 (2026). This skill is a practical adaptation, not the authors' trained classifier or a reproduction of their benchmark.

## When to use

- Analyze a complete short story or a clearly bounded excerpt.
- Compare stories or drafts, preferably written to the same premise.
- When explicitly asked, revise a story's structure to serve an author's intent.
- Design a feature-extraction or comparative research workflow.

Do not apply fiction findings to factual reports, email or marketing copy without identifying that as an unvalidated extension. Do not silently rewrite when asked only to analyze. Do not treat narrative traits as proof of AI use, plagiarism, copyright eligibility or literary merit.

## Inputs and defaults

Accept the text, optional premise, genre, author goals and mode: `analyze`, `compare`, `revise`, or `research`. Default to `analyze`; if no story is supplied, ask for the story or excerpt. No external service, model download or training is needed for the default workflow. Obtain permission before sending private manuscripts to an external service.

## Procedure

### 1. Establish scope without guessing authorship

State whether the input is complete, an excerpt, or an outline. Preserve names, premise, requested genre and constraints. In comparisons, label texts A/B/etc.; do not let known source identities drive feature assignment. For research, randomize presentation order reproducibly and keep the mapping separately.

Read the full available text. If only part fits, process scene by scene, preserve global causal and temporal maps, and mark any unassessed remainder. Never score a global ending or arc from an opening alone.

### 2. Extract a neutral narrative map

Read `references/narrative-map.md`. Extract characters, relationships, concrete events and causal links, plot, setting, revelation, temporal order and perspective. Track the difference between chronological event order and presentation order. Separate directly shown facts from interpretations; attach scene/paragraph evidence. Use null for genuinely absent or inapplicable fields. Unknown because text is missing is a separate status.

Keep style notes separate. For structural comparison, compare these maps first rather than sentence texture. Situatedness—the story's thematic, intertextual and reader-facing positioning—is included in the practical map as an explicit extension.

### 3. Assign features by dimension

Read `references/core-features.md`. Assign the 30 distinct core feature axes in separate dimension passes, not one undifferentiated mega-pass. Consult the original story, not just the compressed map, for assignment.

For each feature record:
- stable feature id and name;
- value in its defined response domain;
- `status`: assessed / absent / not_applicable / insufficient_text;
- short evidence with scene or paragraph references;
- confidence: high / medium / low;
- interpretation only where needed.

Keep missingness outside the response domain; never encode unknown as zero, no, or the lowest scale value. A multi-select may be empty only when no listed modality/function is actually present. Distinguish minor presence from a dominant function. Resolve apparent contradictions with scene-level evidence rather than forcing one interpretation.

The reference's intermediate scale anchors and normalized option spelling are adaptations. They are not guaranteed byte-compatible with the released taxonomy. Use the released feature definitions for exact research replication.

### 4. Explain decisions, not a verdict

Group observations into thematic framing, sensory/interior focus, causal/plot structure, temporal/revelation design and reader/world engagement. Describe what the text does and its effect on the reader. A linear plot, explicit theme, bodily emotion or protagonist-driven ending may be exactly right for the genre.

Do not count traits to invent an “AI probability,” human-likeness score or originality percentile. A trained and validated classifier is required for calibrated predictions. The paper's dataset-level results do not establish an individual story's origin. Rarity requires a reference corpus and is not quality or legal originality.

### 5. Compare or revise only as requested

**Compare:** Align corresponding features, give evidence from each draft, describe trade-offs against the stated goal. Differences caused by distinct premises are confounds, not source fingerprints.

**Revise:** Pick a small number of consequential structural changes, preserving author constraints and voice. Examples: let action carry a theme instead of adding a closing explanation; make a subplot change the main conflict; stage a revelation so an earlier scene is reinterpreted; vary emotional expression where repeated bodily cues are monotonous. Do not mechanically add flashbacks, moral ambiguity, named references or loose ends to imitate a population. Do not remove good sensory writing just because it is common in the study.

Deliver the requested draft first, followed by a brief change note. A feature recheck is only a consistency check of requested edits, not a claim of improved quality or undetectability.

**Research:** Read `references/research-notes.md`; keep discovery, feature selection and evaluation separated by prompt groups. Use authorized or public-domain text, not a new download of Books3. Report unrun steps honestly.

## Output contract

For ordinary analysis, provide:
1. A short account of the story's strongest structural choice and main tension or trade-off.
2. A compact narrative map.
3. An evidence-backed feature profile; group rows by dimension.
4. Only if requested, concrete revisions or a comparison.
5. Scope limitations and the paper citation.

For machine-readable output use:
```json
{
  "mode": "analyze",
  "scope": {"kind": "complete_story", "limitations": []},
  "narrative_map": {},
  "features": [
    {"id": "SS01", "value": 4, "status": "assessed", "evidence": [{"location": "paragraph 8", "observation": "Narrator explicitly states the lesson."}], "confidence": "high"}
  ],
  "structural_findings": [],
  "requested_changes": [],
  "authorship_verdict": null,
  "method": "StoryScope-inspired qualitative adaptation"
}
```
This is an output shape, not a prefilled assessment. Never copy its example value into a real analysis without evidence.

## Final consistency check

Confirm every requested dimension was assessed or marked missing, all values are legal, evidence refers to supplied text, and stylistic observations remain separate. Confirm analysis did not become an unasked rewrite or an unsupported authorship verdict. See `references/example.md` for an original synthetic illustration.

## Source

https://arxiv.org/pdf/2604.03136 — §§2–5; Appendices B–D, H–J; Tables 14–16; Figure 8. Read version: v6, August 10, 2026. All claimed experimental performance belongs to the paper; none is established for this skill.
