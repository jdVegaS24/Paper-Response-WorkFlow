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

## Page 1: Editorial metadata and opening

Use the current date unless the user supplies a submission date. Present:

```latex
\begin{flushright}
\today
\end{flushright}
\textbf{Dr. Editor Name} \newline
Editor, Journal Name \newline
\newline
Dear Editor: \newline
\newline
\indent ... paper entitled ``Exact Paper Title'' (ID: MANUSCRIPT-ID).
```

Retain the UM/OM explanation when revised and original manuscript references are used. Close the first page with the standard hearing-from-you paragraph, `Sincerely,` and `The Authors.`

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

## Editor page

Create this page only when the editor supplied comments. Put every editor request in one italicized bullet list, followed by one consolidated response:

```latex
\clearpage
\section*{Editor's Comments}
\textbf{Editor's comment.}
\begin{itemize}
    \item \textit{Exact editor request.}
\end{itemize}

\textbf{Authors' response.}
Response to the Editor...
```

Do not create an empty editor page.

## Reviewer page

Start every reviewer on a new page. Keep the reviewer's introductory assessment unnumbered:

```latex
\clearpage
\section{Reviewer 1's Comments}
\textbf{Reviewer's comment.}
\textit{Exact general assessment from the reviewer.}\\

\textbf{Authors' response.}
General acknowledgment...
```

Then enumerate only the actionable requests:

```latex
\begin{enumerate}[label=\textbf{1.\arabic*},itemsep=2pt,parsep=10pt]
\item \textbf{Reviewer's comment.}
\textit{Exact request.}\label{1.1}

\textbf{Authors' response.}
Point-by-point response.

\begin{description}
\item[]
\textbf{Text in manuscript: [UM,~Sec.~X] (Section Name)}
\newline \\
\textsf{\textcolor{blue}{Exact revised manuscript text.}}
\end{description}
\end{enumerate}
```

Repeat for each reviewer, changing the section and label prefix. Use `\section*` instead of numbered sections only when the existing project does so consistently.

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
