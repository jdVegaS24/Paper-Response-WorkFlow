---
name: paper-revision-workflow
description: >-
  Coordinate an academic paper revision across a journal decision file, a response-letter
  Overleaf project, and a revised-manuscript Overleaf project. Use when addressing editor or
  reviewer requests one at a time, drafting a response for author approval, implementing the
  approved change in the manuscript, and then updating LetterR2.tex with the verified final
  text. Trigger for requests such as "contestemos R1.1", "aprobado, modifica la carta y el
  manuscrito", or workflows involving two Overleaf project IDs. Compose template-letter for
  response formatting and overleaf-paper-sync for safe Git synchronization. Enforce a fresh
  pull before every project update and mark all revised manuscript content and newly added
  bibliography content with LaTeX blue revision markup.
---

# Paper Revision Workflow

Coordinate the scientific response, manuscript implementation, and response-letter update without merging the responsibilities of the companion skills.

## Bundled workflow components

This repository is a self-contained package. Read and follow [bundled-skills/template-letter/SKILL.md](bundled-skills/template-letter/SKILL.md) for decision extraction, reviewer-comment fidelity, response structure, and manuscript quotations. Its `assets/LetterR2-template.tex` and `references/format-contract.md` define the mandatory response-letter format.

Read and follow [bundled-skills/overleaf-paper-sync/SKILL.md](bundled-skills/overleaf-paper-sync/SKILL.md) separately for each Overleaf repository. Preserve its authentication, clean-worktree, preflight, validation, commit, rebase, and push rules. Do not require users to install either companion skill separately.

Read [references/comment-lifecycle.md](references/comment-lifecycle.md) before processing the first comment in a revision.

## Mandatory response-letter format

Use the bundled `template-letter` format contract and template for every new response letter. When an Overleaf project already contains the user's response-letter template, inspect it and preserve its established layout; the user's project is the visual and structural source of truth. The canonical format in this package is based on the user's Overleaf letter template and requires:

- an opening page with manuscript ID, paper title, journal, authors, editor, the standard explanation of UM/OM notation and blue revision text, and the authors' sign-off;
- this standard opening paragraph, kept verbatim unless the user asks to change it:
  `We have carefully analyzed all the comments and recommendations. In response, we are executing a comprehensive revision of the manuscript to address every issue raised. In the point-by-point sections below, all editor and reviewer comments are reproduced verbatim in shaded boxes, followed by our detailed responses and precise manuscript revisions. For clarity purposes, the figures, equations, references, sections, propositions, appendices and tables included in this response that refer to the updated manuscript (UM) are labeled as (UM, Fig. #), (UM, Eq. (#)), [UM, Ref. [#]], [UM, Sec. #], [UM, Prop. #], [UM, Remark #], and (UM, Table #), respectively. Likewise, to refer to the original manuscript (OM), we use the previously defined abbreviations with the acronym OM. Also, the text in blue font refers to the changes made in the updated manuscript with respect to the original manuscript.`
- an Editor Comments section after the opening page, allowed to flow onto as many pages as needed;
- every editor and reviewer comment reproduced verbatim in the shaded `reviewercomment` box style, followed by the authors' response outside the box;
- every reviewer section starting on a fresh page, with no forced page break between that reviewer's individual comments unless needed for layout;
- exact journal and manuscript metadata from the decision and manuscript sources; never leave template placeholders or invent missing details.

Do not substitute another bundled or globally installed response-letter style for this format. Keep requested user-specific changes to this format explicit and scoped.

## Inputs

Collect these inputs once per revision:

1. **Decision file**: PDF, DOCX, TXT, email export, or another readable decision document.
2. **Letter Overleaf ID**: project containing `LetterR2.tex` or the response letter.
3. **Manuscript Overleaf ID**: project containing the revised paper.

Accept optionally:

- code or simulation repository;
- local data/results paths;
- target comment such as `E.1`, `R1.1`, or `R2.4`;
- journal deadline or formatting constraints.
- collaborator-owned Overleaf projects that require a different Overleaf Git token
  from the user's default account. Treat every collaborator token as a secret and
  route authentication through the secure local Git credential prompt or credential
  manager described by `overleaf-paper-sync`; never store or embed the token in
  chat-visible text, files, command lines, commit messages, or remote URLs.

Retain these inputs for subsequent comments in the same task. Do not ask the user to repeat them. If the two Overleaf IDs are identical, use one clone while preserving the same manuscript-first sequence.

## Initialize the revision

1. Verify both Overleaf IDs and map each remote to its correct role. Never push letter changes to the manuscript project or manuscript changes to the letter project.
2. Read the decision file and build an exact inventory of editor and reviewer comments using `template-letter`.
3. Pull both clean projects with `overleaf-paper-sync`; inspect and preserve uncommitted user changes.
4. Identify the main manuscript file, bibliography, response letter, figures, algorithms, appendices, and relevant code repository.
5. Create `paper-revision-tracker.md` beside the local clones from [assets/revision-tracker-template.md](assets/revision-tracker-template.md). Keep it outside both Git repositories unless the user explicitly requests otherwise.
6. Record comment identifiers, exact summaries, dependencies, and status. Use `E.n` for editor requests and `R<reviewer>.<request>` for reviewer requests.

## Mandatory fresh-sync rule

Never edit an Overleaf-backed file from a stale local clone.

1. Run `git status --short --branch` in the target repository immediately before every update.
2. If the worktree is clean, run the `overleaf-paper-sync` preflight/pull immediately before editing.
3. If the worktree is dirty, inspect and preserve the local changes. Do not pull blindly, overwrite them, or begin new edits until the local and remote state can be reconciled safely.
4. Treat failure to complete the fresh pull as a blocker for that update; do not continue from an older snapshot.
5. Pull the manuscript immediately before manuscript edits.
6. Pull the letter project again immediately before letter edits, even if it was already pulled at the start of the comment or before manuscript work.
7. Keep the final pull/rebase-before-push protection from `overleaf-paper-sync` in addition to these pre-edit pulls.

Apply this rule every time the user asks to update, modify, correct, add, remove, or revise anything in either project. A pull performed for a previous comment or earlier phase does not satisfy the next update.

## Mandatory blue revision markup

Mark every addition or modification made to the revised manuscript with `\textcolor{blue}{...}` so the journal can identify the revision.

- Wrap newly inserted or rewritten prose in `\textcolor{blue}{...}`.
- Mark new or modified captions, table text, algorithm text, footnotes, assumptions, remarks, and mathematical explanations in blue.
- For equations, arrays, tables, or other structures that cannot safely be wrapped as one text argument, apply `\textcolor{blue}{...}` to each printable text/math fragment using the project's established LaTeX convention. Never break environments, labels, citations, or cross-references merely to apply color.
- Keep unchanged surrounding text black. Do not recolor an entire existing section when only one sentence changed.
- Verify that the manuscript loads `xcolor` or `color` and that the revised PDF visibly renders the new content in blue.

Apply the same rule to bibliography updates:

- Every newly added `.bib` entry must use `\textcolor{blue}{...}` in all fields that are printed in the bibliography, including authors, title, venue, year, volume/number, pages, DOI, URL, or note as applicable.
- For an existing reference that is corrected or updated, mark every changed printed field with `\textcolor{blue}{...}`.
- Preserve the BibTeX key and entry structure without color commands. Keep author separators and BibTeX parsing valid; apply field-safe color grouping rather than turning multiple authors into one corporate author.
- Compile and inspect the rendered bibliography. Confirm that the entry is blue, author formatting remains correct, DOI/URL output works, and no BibTeX warning or malformed entry was introduced.
- Keep the citation command in manuscript prose inside the surrounding blue revised sentence when that citation was newly added.

## Mandatory acronym audit

Before inserting any text into the main manuscript, identify every acronym that the new text will use and search the complete current manuscript to determine whether each one has already been defined before the intended insertion point. If no valid prior definition exists in the main body, define the full term followed by the acronym in parentheses at its first occurrence in the inserted text. Never insert first and audit later.

Inspect the title, abstract, acronym list, main text before the insertion point, captions, tables, appendices, and bibliography-facing prose rather than assuming that a familiar acronym has already been introduced.

- At the first occurrence in the main manuscript body, write the full term followed by the acronym in parentheses, for example `central limit theorem (CLT)` or `roadside unit (RSU)`.
- Treat the abstract and main body as separate acronym contexts when the journal style requires definitions in both; an abstract definition alone does not automatically justify an undefined acronym in the Introduction.
- If the acronym was already defined earlier in the same context, use only the acronym and do not redefine it.
- Prefer the full term without creating an acronym when it appears only once or when an acronym would be introduced before the manuscript's intended formal definition.
- Follow the project's established `acronym`, `glossaries`, or manual-definition convention. Preserve correct singular/plural forms and capitalization.
- Mirror the final acronym expansions in the response letter's manuscript quotation. Do not let the letter quote contain an undefined acronym that the revised manuscript does not contain at that location.
- Before each push, search all occurrences of every newly used acronym and verify definition order manually. Include this check in the completion report when acronyms were added or moved.

## Mandatory UM reference-number parity

Keep every numeric reference mentioned in the response letter synchronized with the current updated manuscript.

1. After every manuscript or letter pull/rebase, determine the manuscript's current citation-number mapping. Treat the compiled `.bbl` or compiled PDF bibliography as authoritative when available; otherwise derive the citation order from the current LaTeX source and mark it provisional until compilation can be checked.
2. Before each manuscript push, identify whether added, removed, or moved citations renumber any downstream references used in the response letter.
3. Before each letter push, compare every `[UM,~Ref.~[\#]]` added or affected by the current change against the current manuscript mapping. Also update earlier completed responses when their cited reference numbers shifted.
4. Repeat the comparison after the final pull/rebase immediately preceding each push because collaborator changes may alter citation order.
5. Treat any unresolved mismatch between the manuscript and letter as a blocker. Never push a letter with assumed or stale UM reference numbers.

## Phase 1: Analyze and propose

When the user selects a comment, remain read-only in both Overleaf projects until explicit approval.

Present:

1. the exact reviewer or editor request;
2. the technical interpretation and what must be demonstrated;
3. evidence already available in the manuscript, code, figures, or literature;
4. the proposed `Authors' response`;
5. the exact proposed manuscript change and location;
6. required equations, references, experiments, figures, tables, or code changes;
7. risks, dependencies, or unresolved scientific questions.

Mark the tracker entry `Awaiting approval`. Do not edit or push the letter or manuscript during this phase.

## Approval contract

Treat `Aprobado`, `Approved`, or another explicit approval that clearly identifies the current comment as authorization to implement that comment in both projects.

- `Aprobado solo manuscrito`: update only the manuscript and leave the letter pending.
- `Aprobado solo carta`: update only the letter, but do not claim unimplemented manuscript changes. Mark proposed quotations clearly when needed.
- `Ajusta...`, `Revísalo...`, or a correction from the user: revise the proposal without editing either project.
- Ambiguous praise or discussion is not approval.

Approval applies only to the active comment and agreed scope. Ask again if implementation requires a materially different model, experiment, conclusion, or claim.

## Phase 2: Implement the approved comment

Use this order by default:

1. Check manuscript status and complete a fresh manuscript pull immediately before editing.
2. Implement required code, experiment, bibliography, figure, table, equation, or prose changes.
3. Edit the manuscript project first. Keep changes scoped to the approved comment and apply the mandatory blue revision markup.
4. Validate scientific consistency, acronym definition order, revision coloring, bibliography rendering, UM reference-number parity, references, labels, figures, equations, code outputs, and LaTeX.
5. Commit and push the manuscript with `Codex: address R1.1 in manuscript`, replacing the identifier as needed.
6. Re-read the final manuscript diff and capture the exact inserted or revised text and its final location.
7. Check letter-project status and complete a new fresh letter pull immediately before editing the response letter.
8. Update the response letter with the definitive response, evidence, manuscript location, and exact blue quotation using `template-letter`.
   Preserve the established response-letter style for the manuscript-change heading:
   `\\ \\`
   `\textbf{Manuscript Changes:} [UM,~Sec.~I]`
   with the corresponding UM location inline. Use the corresponding
   UM object such as `(UM,~Fig.~\#)`, `(UM,~Eq.~(\#))`,
   `(UM,~Table~\#)`, `[UM,~Ref.~[\#]]`, `[UM,~Prop.~\#]`, or
   `[UM,~Remark~\#]`. Do not write narrative phrasing in the heading such as
   `Manuscript Changes: In [UM,~Sec.~I], we added...`; place any explanation or quoted blue
   manuscript text after this heading inside the established `quote` environment. If another block follows a displayed
   environment such as `quote`, do not use `\\ \\` immediately after
   `\end{quote}` because LaTeX raises `There's no line here to end`; use a
   safe vertical-space command such as `\vspace{1em}` before the next heading.
   When the quoted manuscript change in the response letter includes a displayed
   equation, tag that displayed equation in the letter as
   `\tag{UM,~Eq.~(\#)}` using the corresponding original-manuscript equation
   number as the base identifier. For inserted equations that should not
   renumber the revised manuscript, prefer suffix-style tags such as `20a`,
   `20b`, etc., and mirror them in the response letter as
   `\tag{UM,~Eq.~(20a)}`, `\tag{UM,~Eq.~(20b)}`, and so on.
   For explicit `References:` lists in the response letter, avoid `itemize`
   when it disrupts margins, and do not append `\\ \\` to the `References:`
   heading. Prefer plain paragraphs:
   `\par\medskip\noindent\textbf{References:}`
   `\par\smallskip`
   `\noindent [UM,~Ref.~[\#]] ...`
   If the references correspond to a quoted blue manuscript change, keep the
   `References:` block inside the same `quote` environment so it aligns with
   the quoted manuscript text.
   Also, do not repeat reviewer-item numbers inside the shaded
   `reviewercomment` text when the box title already identifies the comment,
   e.g. use `[R1-2]` in the title and omit the leading `2.` from the italicized
   comment body.

   When one reviewer response reports changes in two or more distinct manuscript
   locations, use separate `Manuscript Changes:` blocks, each with its own inline
   UM location and matching quotation. Do not combine unrelated excerpts under a
   mixed heading. Give a revised algorithm, figure, or table its own matching block
   and reproduce the complete revised object directly below it. Preserve figures or
   tables already reproduced by the author; reorganize them under the correct
   location instead of deleting or replacing them. Do not place text from one
   manuscript location under another location's heading, and do not announce a
   location unless its corresponding revised content is reproduced or explicitly
   cross-referenced.
9. Validate the response against both the decision comment and final manuscript. Confirm that every author-generated manuscript reference uses the exact UM convention: `(UM,~Fig.~\#)`, `(UM,~Eq.~(\#))`, `[UM,~Ref.~[\#]]`, `[UM,~Sec.~\#]`, `[UM,~Prop.~\#]`, `[UM,~Remark~\#]`, or `(UM,~Table~\#)`, and verify every UM reference number against the current manuscript citation mapping. Remove promises that were not implemented.
10. Commit and push the letter with `Codex: document response to R1.1`.
11. Mark the tracker entry `Completed` and record both commit hashes and verification performed.

If the user explicitly requests letter-first work, draft the response but do not present or push manuscript changes as completed until they are verified. Reconcile the letter after the manuscript is final.

## Comment-specific routing

- **Clarification only**: verify whether manuscript text is needed; update only the letter when no paper change is justified.
- **New reference**: verify the publication from a primary source, add the `.bib` entry with mandatory blue field markup, add the manuscript citation inside blue revised prose, compile and inspect the bibliography, then quote the final discussion in the letter.
- **Equation or model issue**: check notation, assumptions, derivation, implementation, and downstream figures before responding.
- **Simulation or figure request**: update and run the code, verify generated results, add the artifact to the manuscript, then cite it in the letter.
- **Complexity request**: verify algorithm steps and dimensions, derive complexity, add the analysis/table to the manuscript, then summarize it in the letter.
- **Multiple comments sharing one change**: implement once, cross-reference carefully in each response, and avoid duplicate manuscript text.

## Integrity and safety rules

- Never say `we added`, `we corrected`, or `the revised manuscript now includes` before verifying the actual manuscript change.
- Never fabricate experiments, numerical values, citations, figure numbers, section numbers, or commit hashes.
- Preserve reviewer comments verbatim and keep each request assigned to the correct reviewer.
- Preserve bare numbering inside quoted reviewer comments, but use exact UM notation whenever the authors refer to the updated manuscript. For example, change `Ref.~[1]` to `[UM,~Ref.~[1]]` in `Authors' response` while leaving the reviewer's `Reference [1]` untouched.
- Keep letter and manuscript commits separate when they are separate projects.
- Preserve user and collaborator changes in both repositories.
- Complete a fresh pull immediately before every update to either Overleaf project; never rely on an earlier pull.
- Keep every manuscript addition or modification visibly marked in blue, including newly added or corrected bibliography content.
- Do not modify unrelated sections while addressing one comment.
- If results contradict the proposed response, stop before updating the letter and explain the evidence.
- Compile locally when possible; otherwise perform structural checks and ask the user to Recompile in Overleaf.

## Completion report

For each completed comment, report:

- comment identifier and outcome;
- manuscript files and sections changed;
- verification or experiments performed;
- confirmation that manuscript and bibliography revisions render in blue;
- manuscript Overleaf commit hash;
- response-letter location changed;
- letter Overleaf commit hash;
- remaining limitations or follow-up comments affected.

Then state the next pending comment from the tracker without beginning it until the user requests it.
