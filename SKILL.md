---
name: research-skills
description: Read, compare, and organize systems research papers inside an Obsidian-style research vault. Use when Codex needs to work on one of these tasks in a vault with `01_Papers/`, `02_Concepts/`, `03_Comparisons/`, and `04_Topics/`: (1) read one PDF into a paper note, (2) compare multiple paper notes, (3) create a concept note, (4) create a topic note, or (5) run the full end-to-end literature workflow for one topic.
---

# Research Skills

## Overview

Use this skill for literature-reading workflows inside a research vault root. It bundles the workflows for paper reading, paper comparison, concept extraction, topic summarization, and an end-to-end topic pipeline.

## Vault Assumptions

Work inside a vault root with this layout:

- `01_Papers/raw/`
- `01_Papers/notes/`
- `02_Concepts/`
- `03_Comparisons/`
- `04_Topics/`

If the vault root is not the current directory, set `RESEARCH_VAULT_ROOT` before using the bundled scripts.

## Capability Selection

Choose one of these modes:

- `paper-read`: read one PDF from `01_Papers/raw/` and write one note to `01_Papers/notes/`
- `paper-compare`: compare two or more paper notes and write one note to `03_Comparisons/`
- `concept-note`: create or update one concept note in `02_Concepts/`
- `topic-summarize`: create or update one topic note in `04_Topics/`
- `workflow`: run the full topic workflow from PDFs to a final topic note

Use the narrowest mode that matches the user request. Use `workflow` only when the user wants the whole pipeline.

## Preferred Execution

Run the bundled helper when you want a direct Codex execution path:

```bash
scripts/run.sh paper-read "<PDF filename>"
scripts/run.sh paper-compare --output "<Comparison Name>" <note1> <note2> ...
scripts/run.sh concept-note --concept "<Concept Name>" <source1> <source2> ...
scripts/run.sh topic-summarize --topic "<Topic Name>" <source1> <source2> ...
scripts/run.sh workflow --topic "<Topic Name>" --papers "<PDF 1>" "<PDF 2>" ...
```

The helper auto-detects the vault root by walking upward from the current directory. If that fails, set `RESEARCH_VAULT_ROOT=/path/to/vault`.

## Mode Rules

### paper-read

- Read the full rubric in `references/paper-three-pass.md`.
- Follow the three-pass method.
- Write or update exactly one note.
- Keep `## Concepts` focused on 3 to 7 core concepts.
- Put uncertainty into `## Questions` instead of guessing.

### paper-compare

- Read the full rubric in `references/paper-compare.md`.
- Compare notes, not raw PDFs, unless the user explicitly asks to revisit PDFs.
- Include a comparison table plus similarities, differences, trade-offs, and engineering takeaways.

### concept-note

- Read the full rubric in `references/concept-note.md`.
- Prefer specific reusable concepts over generic labels.
- Ground the note in evidence from paper notes and comparison notes.

### topic-summarize

- Read the full rubric in `references/topic-summarize.md`.
- Build a topic map, not a flat summary.
- Organize papers into technical routes and compare those routes.

### workflow

- Read the stage order in `references/workflow.md`.
- Process PDFs into paper notes first.
- Compare the papers next.
- Create only the most valuable concept notes.
- Finish with one topic note and report any missing evidence.

## Output Rules

- Write valid Obsidian Markdown.
- Preserve the directory layout.
- Use `[[Concept Name]]` links for important concepts.
- Mark draft or incomplete outputs explicitly when evidence is limited.
