# Comment Lifecycle

## States

Use exactly one state per editor or reviewer request:

1. `Pending`: extracted from the decision but not analyzed.
2. `Analyzing`: manuscript, code, and evidence are being inspected read-only.
3. `Awaiting approval`: response and manuscript changes were proposed to the user.
4. `Approved`: the user explicitly authorized the proposed scope.
5. `Manuscript implemented`: manuscript change is committed and pushed.
6. `Letter implemented`: response letter is committed and pushed.
7. `Completed`: both required artifacts are verified, or a justified letter-only response is complete.
8. `Blocked`: essential evidence, files, credentials, or a scientific decision is unavailable.

Do not skip from `Pending` to implementation. The approval gate is required unless the user explicitly asks for autonomous implementation of a defined set of comments.

## Proposal packet

Before approval, provide a compact packet:

```text
Comment: R1.1
Reviewer request: [verbatim]
Interpretation: [technical issue]
Recommended position: accept / partially accept / clarify
Proposed response: [draft]
Manuscript action: [file, section, exact planned change]
Evidence needed: [code, equations, references, experiments]
Risks: [limitations or dependencies]
Status: Awaiting approval
```

## Two-project transaction

Treat one approved comment as a coordinated two-project transaction:

```text
Approval
  -> fresh manuscript status check and pull
  -> manuscript implementation with blue revision markup
  -> manuscript validation
  -> manuscript commit and push
  -> exact final text captured
  -> fresh letter status check and pull
  -> letter implementation
  -> cross-check against manuscript and decision
  -> letter commit and push
  -> tracker completed
```

The repositories cannot be committed atomically. If the manuscript push succeeds but the letter push fails, record `Manuscript implemented`, preserve the manuscript commit hash, resolve the letter issue, and resume without repeating or reverting the manuscript work.

Every implementation transition requires a new pull of the repository about to be edited. A pull done during analysis, initialization, another comment, or the other repository does not count. If local changes prevent a safe pull, preserve them and block the transition until they are reconciled.

Before setting `Manuscript implemented`, verify that every manuscript addition or modification is enclosed in valid blue revision markup and that every new or corrected printed bibliography field uses `\textcolor{blue}{...}` without breaking BibTeX formatting.

## Revisions after approval

If implementation produces a small wording adjustment consistent with the approved approach, proceed and report it. If it changes the scientific claim, methodology, experiments, or conclusion materially, return to `Awaiting approval` with the new evidence.

## Shared changes

When one manuscript change addresses several comments, designate one primary comment and list linked comments. Complete each letter response separately, with accurate cross-references, after the shared manuscript change is verified.
