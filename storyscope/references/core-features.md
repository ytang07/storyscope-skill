# Core narrative feature rubric

Adapted from Tables 14–16 of https://arxiv.org/pdf/2604.03136 (v6). Tables 14 and 15 contain 33 directional entries but only 30 distinct axes: emotional expression, reference explicitness and subplot integration appear on both sides with different elevated options. Score each axis once.

The ids below are local to this skill, not the repository's feature ids. The questions paraphrase the paper. Categorical spelling is normalized. Intermediate anchors, where the paper gives only endpoints, are qualitative adaptations; never use these as exact reproduction of the released encoding.

## General scoring

For a 1–5 scale with no more specific anchors: 1 = absent/minimal, 2 = limited/local, 3 = moderate, 4 = extensive, 5 = pervasive/dominant. Interpret the scale in terms of the question, not quality. For scales measuring continuity or unity, 1 means fragmented/weak and 5 means continuous/tightly unified. Cite scene evidence for every assessment.

Ordinal ranges shown only as endpoints in the paper stay descriptive here: do not invent intermediate numeric bins. Retrieve the released taxonomy if numeric encoding is required. Empty multi-select means none of the listed choices applies; unknown stays insufficient_text, not an empty array.

## Situatedness: thematic, intertextual and reader positioning

| Id | Feature / question | Response domain |
|---|---|---|
| SS01 | Thematic Explicitness and Moralizing: how explicitly are themes or morals articulated? | scale 1–5 |
| SS02 | Narratorial Thematic Commentary: does the narrator comment on themes beyond characters' perspectives? | no / yes |
| SS03 | Moral / Philosophical Weighting: how heavily are moral or philosophical questions foregrounded? | scale 1–5 |
| SS04 | Reference Explicitness: are references named, diffuse, or mixed? | none / explicit_named / implicit_echoes / balanced_mix |
| SS05 | Intertextual Strategy Types: which forms of engagement with other texts are used? | multi: explicit_named / retelling / pastiche / myth_religion / self_referential |
| SS06 | Fourth-Wall Permeability: how much is the boundary between story-world and reader broken? | ordinal 1–4: none through radical violations |

A character addressing another character is not reader address. A vague echo is not a verified named reference. Do not invent a source work to fill SS05.

## Agents

| Id | Feature / question | Response domain |
|---|---|---|
| SS07 | Dominant Emotional Expression: how are emotions most commonly conveyed? | explicit_labels / embodied_metaphors / behavioral_cues / ambiguous |
| SS08 | Character Introduction: what device primarily introduces the central character? | external_desc / in_action / in_dialogue / inner_thought / others_reports |

An ambiguous expression classification is an actual narrative choice, not a substitute for missing text. Character agency is not simply virtuous behavior.

## Plot

| Id | Feature / question | Response domain |
|---|---|---|
| SS09 | Thematic Unity: how strongly do subplots and flourishes serve a central thematic concern? | scale 1–5 |
| SS10 | Agency in Resolution: what drives resolution? | protagonist_choice / mixed / external_fate |
| SS11 | Subplot Integration: how do subplots relate to the central theme? | no_subplots / thematically_parallel / contrasting / independent |
| SS12 | Moral Polarity Toward Protagonist: how does the narrative frame the protagonist's choices? | clearly_positive / ambivalent_mixed / clearly_negative |

Do not confuse SS10 with SS12. The study finds protagonist-choice resolutions more prevalent in AI stories, but morally ambivalent framing more prevalent in human stories. Agency itself is not a human-writing marker. An excerpt without a resolution cannot establish SS10.

## Events

| Id | Feature / question | Response domain |
|---|---|---|
| SS13 | Continuity of Main Causal Chain: how continuous is the chain from inciting incident to ending? | scale 1–5 |
| SS14 | Mode of Resolution: how is the main event chain resolved? | resolved_externally / resolved_internally / unresolved |

SS14's internal acceptance versus external action is distinct from SS10's protagonist versus fate. Explain causality from concrete events, not from temporal adjacency alone.

## Setting

| Id | Feature / question | Response domain |
|---|---|---|
| SS15 | Dominant Sensory Modalities: which senses are most frequently engaged? | multi: visual / auditory / olfactory / tactile / gustatory / kinesthetic |
| SS16 | Setting as Psychological Mirror: how much does the environment mirror inner states? | scale 1–5 |
| SS17 | Sensory Density: how dense is sensory description? | scale 1–5: minimal through lush |
| SS18 | Opening Spatial Grounding: how clearly does the opening locate the reader? | ordered: none_vague / minimal / clear_local / clear_local_global |
| SS19 | Spatial Granularity Level: how fine-grained is depicted physical space? | descriptive ordinal: very_low through high; intermediate bins unspecified here |
| SS20 | Environmental and Ecological Emphasis: how prominent are nature or ecology? | scale 1–5 |
| SS21 | Location Variety Scope: how many distinct locales does the story inhabit? | descriptive ordinal: single through multiworld; intermediate bins unspecified here |

Do not count a passing smell as a dominant modality. Map physically different locations, not merely different names for one room. Setting as mirror requires a relationship to mental state, not weather alone.

## Perspective

| Id | Feature / question | Response domain |
|---|---|---|
| SS22 | Dialogue Function: what main functions does dialogue serve? | multi: advance_plot / reveal_character / worldbuilding / philosophical / comic |
| SS23 | Depth of Interior Access: how deeply does narration enter inner life? | scale 1–5 |
| SS24 | Frequency of Direct Reader Address: how often does narration address its reader? | ordered: never / occasional_asides / frequent_structural |
| SS25 | Dialogue-to-Narration Proportion: how much direct dialogue is present? | scale 1–5: no dialogue through dialogue dominates |

Explicit moral exposition by the narrator and characters debating philosophy are separate features. Interior access is not equivalent to omniscience.

## Revelation

| Id | Feature / question | Response domain |
|---|---|---|
| SS26 | Pre-Threat Character Investment: how much investment is built before major jeopardy? | scale 1–5 |
| SS27 | Depth of Recontextualization After Surprise: how far does a revelation reinterpret earlier scenes? | scale 1–5: none through complete rereading |
| SS28 | Nonlinear Framing for Delayed Disclosure: how much do time jumps stage revelations? | scale 1–5: linear through heavily fragmented |

If there is no major threat or surprise, mark the corresponding question not_applicable unless the full released feature definition specifies otherwise. Do not penalize a slice-of-life story for intentionally lacking a twist.

## Temporal structure

| Id | Feature / question | Response domain |
|---|---|---|
| SS29 | Degree of Chronological Discontinuity: how often does narration jump across time? | scale 1–5 |
| SS30 | Anachrony Intensity: how strongly are flashbacks or flash-forwards used? | scale 1–5: absent through dominant |

Discontinuity frequency, displaced-time extent, and revelation function are distinct. Mere recollection mentioned in dialogue does not necessarily constitute a fully dramatized flashback.

## Interpretation limits

These are descriptive axes, not an improvement checklist. The paper reports population differences, not rules that a human must write nonlinearly or that an AI cannot write an ambiguous story. No individual feature proves source, no combination guarantees evasion, and a rare combination need not make a good story. Social-network structure is analyzed in the narrative map even though this compact core rubric has no SOC feature; model fingerprint traits must not be invented to fill that gap.
