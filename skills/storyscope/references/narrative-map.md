# Narrative map

Adapted from the paper's Figure 8; https://arxiv.org/pdf/2604.03136. This is a practical schema, not the exact research extraction prompt. `structure_notes` and `situatedness` are additions to make coverage explicit. Return concise descriptions with evidence locations; do not reproduce large manuscript passages.

```json
{
  "story": {
    "agents": {"major_characters": [], "supporting_characters": []},
    "social_network": {"relationships": []},
    "events": {"sequence": [], "causality": [], "narrative_schema": null},
    "plot": {"themes": [], "summary": null, "moral": null, "central_obstacle": null, "central_conflict": null, "narrative_archetype": null, "plot_arc": null},
    "setting": {"locations": [], "time_period": null, "atmosphere": null}
  },
  "discourse": {
    "revelation": {"suspense": null, "curiosity": null, "surprises": []},
    "temporal_order": {"structure": null, "duration": null, "flashbacks": [], "time_jumps": [], "scene_duration": []},
    "structure_notes": {"presentation_order": [], "chronological_order": [], "frames": [], "subplots": []}
  },
  "narration": {
    "perspective": {"point_of_view": null, "focalization": [], "dialogue_speakers": []},
    "style": {"allusions": [], "figurative_language": [], "imagery": [], "sentence_complexity": null, "evaluative_language": []}
  },
  "situatedness": {"thematic_commentary": [], "intertextual_references": [], "reader_address": []},
  "evidence": [],
  "unassessed_fields": []
}
```

## Field guidance

- Major characters: name as written, narrative role, attributes, emotional trajectory, motivation trajectory, trope if supported. Unnamed characters remain unnamed. Supporting characters get a one-line role.
- Relationships: enduring bonds, power, tension and changes, not just a cast list. An explicit relationship can be absent even when two people share a scene.
- Events: identify beats with who, where, what and when. Use event ids for causal links. Distinguish a supported cause from an inference.
- Plot: give a 2–3 sentence summary and a moral only if signaled. Describe subplot interactions and closure, not just a generic rising-action diagram.
- Setting: note scene-level versus global scope. Do not infer a historical date merely from atmosphere.
- Revelation: suspense concerns withheld outcomes; curiosity concerns withheld antecedents. Surprises record what changes and when it is revealed.
- Time: preserve all branches, flashbacks and overlaps. State linear, nonlinear or mixed; indicate unresolved order instead of inventing dates.
- Perspective: distinguish narrator from focal character; record scene shifts and direct-dialogue speakers. Allow mixed or ambiguous narration in this adaptation.
- Style: keep diction, syntax, rhythm and figurative texture outside structural conclusions. If a question can only be answered from prose texture, classify it as style-dependent.
- Evidence: location plus a brief observation, with a short quote only when needed. Mark inferred interpretations explicitly.
- Missing information: null/empty arrays mean genuinely absent or inapplicable where appropriate; `unassessed_fields` identifies information unknown due to incomplete input. Do not confuse the two.
