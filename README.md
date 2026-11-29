# StoryScope Skill

An open-source agent skill for evidence-backed fiction analysis, draft comparison, and deliberate structural revision. Inspired by **StoryScope: Investigating idiosyncrasies in AI fiction** (Russell et al., 2026).

**This is an independent qualitative adaptation—not the paper authors' official implementation, trained classifier, or benchmark reproduction.** It does not determine whether a story was written by AI.

## What it does

- Maps characters, relationships, events, causality, plot, setting, revelation, time, and perspective.
- Assesses 30 core narrative feature axes with text evidence and explicit uncertainty.
- Compares drafts against the writer's goals.
- Revises narrative structure only when requested.
- Keeps missing text separate from absent features and avoids unsupported authorship or originality scores.

No runtime dependencies, model downloads, API keys, or training are required by the package. An agent that supports Markdown skills reads the instructions and performs the analysis; this repository is not a standalone analysis program.

## Install

### Preview the prepared plugin locally

Clone this repository or extract the package, then run these commands from its root.

Validate both manifests:

```sh
claude plugin validate .claude-plugin/plugin.json --strict
claude plugin validate .claude-plugin/marketplace.json --strict
```

Try the plugin without installing it or changing your settings:

```sh
claude --plugin-dir .
```

Inside that session, invoke:

```text
/storyscope:storyscope
```

To test the full local marketplace installation instead:

```sh
claude plugin marketplace add .
claude plugin install storyscope@ytang07-storyscope
claude plugin list
claude plugin details storyscope
```

Start a new session and use `/storyscope:storyscope`. To remove this local test installation and marketplace:

```sh
claude plugin marketplace remove ytang07-storyscope
```

### Install through GitHub

In your terminal:

```sh
claude plugin marketplace add ytang07/storyscope-skill
claude plugin install storyscope@ytang07-storyscope
```

Start a new Claude Code session and invoke `/storyscope:storyscope`.

This is a self-hosted marketplace, not a listing in Anthropic's directory. Publishing the repository does not submit the plugin to that directory.

### Install the skill without a plugin

From a checkout or extracted package containing this layout, copy the whole skill folder. For all your Claude Code projects:

```sh
mkdir -p ~/.claude/skills
cp -R skills/storyscope ~/.claude/skills/storyscope
```

Or, from your target project's root, use its project-local skills directory (replace the source path with your extracted package's location):

```sh
mkdir -p .claude/skills
cp -R /path/to/storyscope-skill/skills/storyscope .claude/skills/storyscope
```

Start a new session and invoke `/storyscope`. Choose either standalone or plugin installation to avoid duplicate skill entries. If a `storyscope` destination already exists, back it up before replacing it; don't nest a new copy inside it.

Other skill-capable agents may use a different directory. Keep `SKILL.md` and `references/` together. If your agent does not support skills, give it `skills/storyscope/SKILL.md` and the referenced documents as context.

## Use

Ask your agent:

```text
Use StoryScope to analyze this story. Give an evidence-backed narrative map
and all 30 core features. Do not rewrite it or guess its authorship.

[Paste a story you are authorized to analyze.]
```

For a comparison:

```text
Use StoryScope to compare drafts A and B against my goal of building suspense.
Explain the structural trade-offs with paragraph evidence. Do not rewrite either.
```

For a revision:

```text
Use StoryScope to revise this story so its revelation recontextualizes an earlier
scene. Preserve the premise, names, voice, and ending. Give the revised draft
first, followed by a short change note.
```

Modes: `analyze` (default), `compare`, `revise`, and `research`. With no story supplied, the skill asks for one.

## Package

| File | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Plugin identity, version, and license |
| `.claude-plugin/marketplace.json` | Self-hosted catalog pointing to this repository's root |
| `skills/storyscope/SKILL.md` | Workflow, safeguards, and output contract |
| `skills/storyscope/references/narrative-map.md` | Structured narrative map |
| `skills/storyscope/references/core-features.md` | 30-axis rubric and scoring domains |
| `skills/storyscope/references/example.md` | Original synthetic miniature and selected assessments |
| `skills/storyscope/references/research-notes.md` | Research protocol, paper results, and reproduction caveats |

The worked example intentionally shows a selected profile, not a complete 30-feature assessment. Feature IDs and intermediate scale anchors are local adaptations, not guaranteed compatible with the authors' released encoding.

## Limitations and privacy

These features describe narrative choices, not literary quality, legal originality, plagiarism, or proof of AI use. The paper's reported experimental results do not measure this skill. The package contains no trained detector, full 304-feature taxonomy, research corpus, or model-specific classifier.

Use only manuscripts you have permission to analyze. The skill instructs agents to obtain permission before sending private manuscripts to external services; your chosen agent's own privacy and processing settings still apply.

## Source and attribution

Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer, and John Wieting. *StoryScope: Investigating idiosyncrasies in AI fiction*. COLM 2026. arXiv:2604.03136v6, August 10, 2026.

- [Paper](https://arxiv.org/abs/2604.03136)
- [Version used for this adaptation](https://arxiv.org/pdf/2604.03136v6)

The instructions and references paraphrase and adapt the method. The paper PDF, corpus, and authors' implementation are not redistributed here. The synthetic example is original to this package.

## Contributing

Small, focused improvements are welcome. Explain the reason for each change and cite the paper when changing a research claim. Preserve evidence requirements, explicit missingness, and the distinction between qualitative analysis and validated classification. Do not submit private or unlicensed manuscripts.

Run the package checks before proposing a change:

```sh
python3 -m unittest discover -s tests -v
```

## License

This adaptation is licensed under [Apache-2.0](LICENSE). This license covers the repository's original adaptation material; it does not relicense the paper or third-party research artifacts.
