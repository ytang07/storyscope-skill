# Research protocol and caveats

Source: https://arxiv.org/pdf/2604.03136v6 — §§2–5 and Appendices B–D, G–J. These are the authors' reported methods and results, not measurements of this skill.

## Reported design

1. Convert stories to structured templates grounded in narrative dimensions.
2. Compare templates from sources responding to the same prompt, with source identities blinded and presentation order randomized.
3. Discover closed-form features by dimension: categorical, ordinal, scale, binary and multi-select. The study ran three discovery rounds, collected 408 candidates, then deduplicated to 304 with embedding-based single-linkage clustering at cosine similarity 0.85, retaining the feature nearest each cluster centroid.
4. Assign features to full stories in separate dimension passes. The appendix reports mean feature coverage of 95.4% versus 68.4% in a single-call comparison over 12 stories; this is not a promise for a different extractor.
5. Encode nominal categories with one-hot, multi-select with multi-hot, scales/ordinals numerically and binary values consistently. Keep explicit category maps and missingness. The main text and appendix describe binary encoding somewhat differently, so verify the released implementation rather than assuming byte compatibility.
6. Train and evaluate using prompt-level groups. All story variants of a prompt stay in one split. Discover/select features without access to the held-out test set. Fit encoders, scalers and reference distributions only on permitted training data.
7. Report binary macro-F1 and AUPRC; six-way macro-F1 and accuracy. With a 5:1 AI-to-human ratio, an all-AI predictor has about 83.3% accuracy, so raw binary accuracy alone is misleading.
8. Interpret feature importance through prompt-level bootstrap SHAP analysis, not ad hoc counts. The study uses 50 bootstrap iterations. Core features require stable importance, null-label significance and consistent separation across sources. A fingerprint is source-specific and is not a universal human/AI marker.

## Feature variants and reported results

- Full taxonomy: 304 features.
- Strict narrative: 257, excluding the 39 style-dimension features and 8 further style-dependent features.
- Core: 30 unique narrative axes.
- Core plus fingerprints: 101 features; overlap means 30 plus 75 does not imply 105 distinct features.
- Table 2: narrative-only binary macro-F1 93.2%; core-only 84.8%; narrative plus style 96.0%.
- Table 3: narrative-only six-way macro-F1 68.4%; narrative plus style 77.3%.
- “Over 97% retained” concerns the binary comparison (93.2/96.0), not the six-way comparison.
- The style-editing test involved 278 stories from one source; edited macro-F1 93.9% versus 95.5% on their originals. Do not generalize this to all revisions, sources or genres.

## Rarity is conditional on a reference corpus

The paper defines rarity using mean Euclidean distance to k=25 neighbors in an encoded narrative space, with train+validation as the reference pool and percentile calibration against its rarity distribution. Use training-derived normalization and exclude self-neighbors for reference-point calibration. Record all scaling, missing-value, feature and neighbor policies.

Without a sufficiently large, appropriate reference corpus, do not emit a rarity percentile. Similarity to a local sample is not general originality. Statistical rarity is not literary quality, plagiarism evidence or a legal copyright test.

## Reproduction caveats in v6

The paper contains inconsistent split counts: §3 reports 8,739 training prompts and 1,377 test prompts, whereas Appendix D reports 7,383 train / 1,405 validation / 1,384 test, retraining on 8,788 prompts. Several later tables use the 1,377-prompt test set. Resolve against released artifacts before claiming exact replication.

Tables 14 and 15 have 20 AI-elevated and 13 human-elevated directional entries; three axes occur in both. Table 16 therefore covers 30 distinct core axes. Some endpoint labels and rounded gaps also differ across tables. Do not manufacture exact bins or recompute displayed rounded differences as authoritative raw values.

The corpus reports 61,608 nominal story slots and 24 generation refusals. Distinguish requested slots from successfully generated stories; treat refusals as missing, never empty narrative examples.

## Practical safeguards

- Use text the user is authorized to analyze, licensed data or public-domain stories. Do not download Books3 to reproduce the study by default.
- Freeze and version the taxonomy, split manifest, model and preprocessing. Record seeds and feature coverage.
- Confirm human labeling and extraction agreement on a sample; handle disagreements transparently.
- Check length and genre effects, prompt reconstruction artifacts, possible memorization and edited/hybrid text. The study's restricted corpus does not prove generalization to all fiction or future systems.
- Keep analysis separate from classifier training. This package implements a qualitative workflow only; it ships no trained detector, full 304-feature taxonomy, corpus, embeddings or model-specific fingerprint classifier.
- Never claim benchmark reproduction until the actual pipeline has run on an appropriate held-out dataset with measured results.
