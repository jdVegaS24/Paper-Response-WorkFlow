# Paper Response Workflow

This repository packages the `paper-revision-workflow` Codex skill for coordinating a journal revision across:

1. a decision letter,
2. a response-letter Overleaf project, and
3. a revised-manuscript Overleaf project.

It is designed for a one-comment-at-a-time workflow such as:

- analyze one reviewer concern,
- draft the `Authors' response`,
- implement the approved manuscript change,
- sync the manuscript to Overleaf,
- update the response letter with the final verified text,
- sync the letter to Overleaf.

## Required inputs

Use this skill when you have at least:

1. `Decision file`
   - PDF, DOCX, TXT, exported email, or similar.
2. `Letter Overleaf project ID`
   - the project that contains the response letter.
3. `Manuscript Overleaf project ID`
   - the project that contains the revised paper.

Optional inputs:

- local code/simulation repo,
- local data/results,
- a target comment like `R1.8`, `R2.3`, or `E.1`,
- a collaborator-owned Overleaf token handled through secure Git auth,
- deadline or journal-specific constraints.

## What the skill does

- enforces a fresh pull before every manuscript or letter update,
- keeps manuscript and letter updates separated,
- requires approval before implementation when the task starts in analysis mode,
- marks all revised manuscript text in blue with LaTeX markup,
- keeps bibliography updates in blue as well,
- tracks comment status with a revision tracker,
- keeps `UM Ref.` numbering in the response letter aligned with the updated manuscript.

## Recommended usage pattern

Typical prompt:

```text
Use $paper-revision-workflow with my decision letter, the response-letter Overleaf ID, and the manuscript Overleaf ID. Let's address reviewer comment R1.8 first.
```

Typical progression:

1. `Phase 1: Analyze and propose`
   - exact reviewer request,
   - interpretation,
   - proposed `Authors' response`,
   - exact manuscript change,
   - risks/dependencies.
2. `Approval`
   - user explicitly approves the current comment.
3. `Phase 2: Implement`
   - manuscript pull,
   - manuscript edit,
   - validation,
   - manuscript push,
   - letter pull,
   - letter update,
   - validation,
   - letter push.

## Repo contents

- [SKILL.md](./SKILL.md): main skill instructions
- [references/comment-lifecycle.md](./references/comment-lifecycle.md): state machine for each comment
- [assets/revision-tracker-template.md](./assets/revision-tracker-template.md): tracker template
- [agents/openai.yaml](./agents/openai.yaml): display metadata

## Example scenario

Inputs:

- decision letter: `DecisionLetter.pdf`
- letter Overleaf ID: `6a6b6f2575f4d47eeeb00631`
- manuscript Overleaf ID: `693542bcc1463188f5e5d984`

Example task:

```text
Use $paper-revision-workflow with DecisionLetter.pdf, letter project 6a6b6f2575f4d47eeeb00631, and manuscript project 693542bcc1463188f5e5d984. Let's answer R1-8 and then update the manuscript and response letter.
```

## Notes

- The skill assumes Overleaf Git synchronization is handled through the companion `overleaf-paper-sync` skill.
- Do not place Overleaf tokens in repo files, commit messages, or remote URLs.
- The workflow is strongest when used together with a local copy of the decision letter and the two Overleaf-backed repos.
