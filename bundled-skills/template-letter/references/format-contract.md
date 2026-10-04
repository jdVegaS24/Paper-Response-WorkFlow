# Response Letter Format Contract

## Decision source intake

Use the decision file supplied alongside the Overleaf ID. Before writing LaTeX, record:

- editor name, role, journal, decision, date, manuscript title, and manuscript ID;
- the editor's own comments, if any;
- each reviewer's unnumbered opening assessment;
- every actionable request in its original order;
- references, DOIs, equations, figures, tables, or algorithms explicitly mentioned.

For a digital PDF, extract the text and visually verify the pages containing comments. For a scanned PDF, use OCR and compare uncertain words with the rendered page. For DOCX, check paragraphs and tables. For email files, exclude mail-client navigation, signatures, confidentiality notices, and submission instructions unless they belong in the response letter.

Create a count such as `Editor: 3 requests; R1: 7; R2: 14; R3: 6` and verify the same count in `LetterR2.tex` before synchronization.

## Opening page: metadata and letter conventions

Follow the existing `LetterR2.tex` layout in the user's Overleaf project. For a new letter, use the bundled template. The first page has the manuscript metadata header (ID, paper title, journal, authors, and editor), the cover-letter heading, salutation, standard introductory paragraph, and sign-off. Use only verified metadata; keep an unknown field as a clearly flagged placeholder for the user rather than inventing it.

Include this explanatory paragraph verbatim after the salutation and cover-letter introduction:

> We have carefully analyzed all the comments and recommendations. In response, we are executing a comprehensive revision of the manuscript to address every issue raised. In the point-by-point sections below, all editor and reviewer comments are reproduced verbatim in shaded boxes, followed by our detailed responses and precise manuscript revisions. For clarity purposes, the figures, equations, references, sections, propositions, appendices and tables included in this response that refer to the updated manuscript (UM) are labeled as (UM, Fig. #), (UM, Eq. (#)), [UM, Ref. [#]], [UM, Sec. #], [UM, Prop. #], [UM, Remark #], and (UM, Table #), respectively. Likewise, to refer to the original manuscript (OM), we use the previously defined abbreviations with the acronym OM. Also, the text in blue font refers to the changes made in the updated manuscript with respect to the original manuscript.

Keep the standard UM/OM convention and the sign-off (`Sincerely,` / `The authors`). The opening page is followed by a page break before the editor-comment section.

## Updated-manuscript notation

Use the following forms exactly whenever the authors refer to an object in the updated manuscript:

```latex
(UM,~Fig.~\#)
(UM,~Eq.~(\#))
[UM,~Ref.~[\#]]
[UM,~Sec.~\#]
[UM,~Prop.~\#]
[UM,~Remark~\#]
(UM,~Table~\#)
```

Apply this notation in `Authors' response`, location headings, cross-references, and explanatory prose. Example:

```latex
We verified the publication metadata and corrected the title of [UM,~Ref.~[1]].
```

Keep the reviewer's comment verbatim. If the reviewer writes `Reference [1]`, do not rewrite that quoted comment as `[UM,~Ref.~[1]]`; use UM notation only when the authors refer to the revised manuscript.

## Editor section

Start the Editor Comments section on a new page after the opening page. Put the editor's exact assessment and requests in the same shaded `reviewercomment` box style used for reviewer comments, preserving labels such as `[AE-0] [General Assessment]`. Place the authors' response outside the box. The editor section may flow naturally across multiple pages; do not force it to fit on one page or add a page break after each editor comment. If there are no editor comments, omit the empty section.

## Reviewer sections

Start each reviewer on a fresh page with `\clearpage` and a heading matching the established template (for example, `\section{Reviewer 1 Comments}`). Do not force each individual comment onto its own page. Put the reviewer's general assessment in a shaded box titled `[R1-0] [General Assessment]`, followed by the authors' response outside the box. Put each numbered reviewer comment verbatim in its own shaded box titled with its identifier (for example, `[R1-1]`), followed by the authors' response and any verified manuscript changes outside the box. Preserve the original item numbering convention used by the project; do not put a duplicated item number inside the box when the box title already identifies the comment.

Use the project's established `reviewercomment` environment and tcolorbox styling. Keep exact editor/reviewer wording shaded and italicized as in the reference project. Keep responses outside shaded boxes. Quote actual changed manuscript text in blue inside the project's established quotation style, and label its UM location. Never represent proposed or not-yet-implemented text as a completed change.

The editor section begins after the cover page and may span as many pages as the editor's comments and responses require. Each reviewer section begins on a new page regardless of where the previous section ends.

## Fidelity rules

- Copy comments verbatim from the decision source.
- Preserve the decision file's reviewer grouping and request order.
- Preserve citations, equations, DOIs, and suggested references.
- Use the exact UM notation for every author-generated reference to the updated manuscript; never use a bare `Ref.`, `Section`, `Fig.`, `Eq.`, `Table`, `Proposition`, or `Remark` identifier in the authors' response.
- Fix LaTeX escaping only as needed to compile; do not silently rewrite meaning.
- Keep a request's complete wording in one item.
- Use blue only for text that appears in the revised manuscript.
- If no manuscript text has yet been inserted, leave an explicit placeholder rather than presenting proposed prose as completed work.
- Do not reuse labels across reviewers. Reviewer 3 labels must be `3.x`, never `2.x`.
- Avoid mojibake such as `reviewerâ€™s`; store files as UTF-8 and prefer ASCII apostrophes in LaTeX source when practical.

## Response quality

Each substantive response should:

1. Thank the reviewer without excessive repetition.
2. State whether the concern is accepted, partially accepted, or respectfully clarified.
3. Explain the technical action or justification.
4. Identify the exact manuscript location.
5. Quote only the actual revised text.
6. Mention new simulations, figures, tables, references, or equations only after verifying them in the project.
