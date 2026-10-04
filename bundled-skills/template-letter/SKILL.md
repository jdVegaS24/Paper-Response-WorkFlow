---
name: template-letter
description: >-
  Create or update professional LaTeX response-to-reviewers letters from two primary inputs:
  an Overleaf project ID or URL and the journal decision file containing editor and reviewer
  comments. Accept decision letters as PDF, scanned PDF, DOCX, TXT, EML, MSG, or another
  readable attachment. Use for journal rebuttal letters, revision letters, editor responses,
  point-by-point reviewer responses, LetterR2.tex creation, or Spanish requests such as
  "carta de respuesta a revisores". Preserve the project's existing LaTeX style, copy comments
  verbatim in shaded comment boxes, preserve the user's established LetterR2 layout, and
  synchronize through Overleaf Git.
---

# Template Letter

Create a journal response letter that follows the structure of the user's established `LetterR2.tex` format. Treat the user-supplied decision file as the source of truth for editorial metadata and comments, and the revised manuscript as the source of truth for claimed changes.

## Inputs

Require these two inputs:

1. **Overleaf project**: project ID or URL.
2. **Decision file**: local path or attached file containing the decision, editor comments, and reviewer reports.

Accept `.pdf`, scanned `.pdf`, `.docx`, `.txt`, `.eml`, `.msg`, or another format that can be read reliably. Optional inputs include the desired letter filename, revised manuscript path, source-code repository, and whether to create only the skeleton or also draft responses.

When the user supplies both required inputs, proceed without asking for confirmation. If one is absent, first search the provided project and current local context; ask only when the missing input cannot be identified safely.

## Required companion workflow

Use the bundled `overleaf-paper-sync` skill at `../overleaf-paper-sync/SKILL.md` for Git authentication, preflight, validation, commit, rebase, and push. Never request or expose an Overleaf token in chat, files, commands, or remote URLs.

Read [references/format-contract.md](references/format-contract.md) before creating or restructuring a letter. Use [assets/LetterR2-template.tex](assets/LetterR2-template.tex) only when the project has no usable response-letter file.

## Workflow

1. Accept the Overleaf project ID or URL and the decision-file path or attachment. Verify that the decision file exists and is readable.
2. Locate or clone the project with `scripts/prepare_overleaf_project.py`. If an existing clone is dirty, preserve its changes and inspect before pulling.
3. Run the Overleaf preflight workflow before editing a clean clone.
4. Read the decision file with the appropriate document workflow. For a PDF, extract text and render relevant pages; use OCR or visual inspection for scanned pages. For DOCX, inspect paragraph and table content. For email formats, separate headers, decision text, editor comments, and reviewer reports.
5. Identify the response letter and manuscript sources in Overleaf. Search for `LetterR2.tex`, other letter/rebuttal `.tex` files, the manuscript `.tex`, and bibliography files.
6. Extract exact metadata from the decision file: editor name, editor role, journal, manuscript title, manuscript ID, decision type, and decision date. Cross-check title and ID against the Overleaf manuscript when available. Do not guess missing facts.
7. Extract the editor's comments and every reviewer's general assessment and numbered requests verbatim and in their original order. Preserve mathematical notation, references, capitalization, DOIs, and source wording errors unless the user asks for editorial cleanup.
8. Create an internal checklist mapping every extracted comment to its destination: editor page, reviewer overview, or numbered reviewer request. Verify counts before editing LaTeX.
9. If `LetterR2.tex` already exists, preserve its preamble, visual conventions, useful responses, labels, and manuscript quotations. Modify only the requested portions.
10. If no response letter exists, copy the bundled template to `LetterR2.tex`, replace metadata placeholders, and expand the reviewer blocks.
11. Build the letter according to the format contract and bundled `LetterR2-template.tex`:
   - opening page: manuscript ID, paper title, journal, authors, editor, cover-letter heading, the standard UM/OM explanatory paragraph, and sign-off;
   - preserve the standard introductory paragraph verbatim;
   - start `Editor Comments` on a new page after the opening page; let the editor section flow across as many pages as needed;
   - reproduce editor comments and reviewer comments verbatim in the shaded `reviewercomment` boxes, with authors' responses outside the boxes;
   - start every reviewer section on a fresh page, with its general assessment first and unnumbered, followed by that reviewer's point-by-point comments;
   - each reviewer comment is followed by `Authors' response` and, when applicable, the verified changed manuscript text in blue;
   - every reference made by the authors to the updated manuscript uses the exact UM notation defined in the format contract.
12. When drafting substantive responses, verify every claimed revision against the updated manuscript, code, figures, tables, or experiments. Never claim that text or results were added unless they actually exist.
13. When only a skeleton is requested, preserve comments verbatim and insert concise response/manuscript placeholders. Do not invent responses.
14. Compare the finished letter against the extraction checklist. Confirm that no editor or reviewer request is omitted, duplicated, merged, or assigned to the wrong reviewer.
15. Check LaTeX structure, duplicate labels, conflict markers, mojibake, and `git diff --check`. Compile locally when a TeX engine is available; otherwise treat Overleaf as canonical.
16. Show the user the scoped diff summary. Commit and push through the bundled `overleaf-paper-sync` unless the user explicitly requests local-only work.

## Source priority

Use sources in this order:

1. User-supplied current decision file.
2. Current revised manuscript and its bibliography.
3. Existing response letter in the Overleaf project.
4. Prior response letters only as formatting references.

If the supplied decision file is unreadable, incomplete, password-protected, or missing pages, report the exact limitation and ask for a readable replacement. Do not substitute older project comments or fabricate reviewer requests.

## Output rules

- Default filename: `LetterR2.tex`.
- Keep the reviewer's general assessment in its own shaded box, labeled `[R1-0] [General Assessment]` (substitute the reviewer number), before actionable requests.
- Preserve the response project's reviewer identifiers; for the canonical template, use `[R1-1]`, `[R1-2]`, etc. in shaded-box titles, and do not duplicate those numbers in the comment text.
- Start the editor section after the cover page with `\clearpage`; let it flow naturally across pages. Start every reviewer section on a fresh page with `\clearpage`.
- Use the shaded `reviewercomment` box style from the bundled template for verbatim editor and reviewer comments. Keep authors' responses outside the boxes; label them `Authors' response:`.
- Quote inserted manuscript text in blue and identify its section, equation, figure, table, appendix, or reference.
- Preserve UM/OM conventions when the project already uses them.
- In `Authors' response`, manuscript-location headings, and explanatory prose, refer to updated-manuscript objects only with these exact forms: `(UM,~Fig.~\#)`, `(UM,~Eq.~(\#))`, `[UM,~Ref.~[\#]]`, `[UM,~Sec.~\#]`, `[UM,~Prop.~\#]`, `[UM,~Remark~\#]`, and `(UM,~Table~\#)`.
- Do not use bare forms such as `Ref.~[1]`, `Section IV`, or `Fig.~3` when the authors mean the updated manuscript. For example, write `corrected the title of [UM,~Ref.~[1]]`.
- Preserve bare numbering exactly as written inside the reviewer's original comment; UM notation applies to the authors' response, not to the quoted reviewer text.
- Do not collapse multiple reviewer requests into one item.
- Do not paraphrase reviewer comments unless the user explicitly requests a summarized letter.
