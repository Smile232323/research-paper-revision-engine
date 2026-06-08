---
name: research-paper-revision-engine
description: Grounded academic paper revision workflow for LaTeX/PDF manuscripts, experiment-backed claims, related-work reconciliation, table/figure cleanup, reviewer-risk defense, and final submission checks. Use when revising or generating research papers from local code/results/artifacts; when the user asks to polish a paper without fabricating data; when a manuscript feels like an experiment report; when external literature metrics must be integrated carefully; or when LaTeX tables, appendix placement, captions, figures, and PDF formatting need audit-quality treatment.
---

# Research Paper Revision Engine

## Core stance

Revise papers as an evidence-grounded analytical engine, not as a brainstorming writer.
Every scientific claim must be traceable to one of:

1. local experiment artifacts or code;
2. the manuscript itself;
3. verified external literature;
4. clearly marked inference.

Never fabricate data, citations, baselines, p-values, ranks, example cases, or file provenance. If evidence is missing, either inspect the source, mark the gap, or move the claim to a weaker qualitative statement.

## Workflow

### 1. Intake: establish source of truth

Before rewriting major claims, inspect the actual project state.

- Find the manuscript entry point, usually `main.tex`.
- Identify result artifacts, tables, logs, scripts, and README files that define which numbers are current.
- Identify template or venue constraints.
- Check whether appendix/main-text split already exists.
- If external baselines or literature metrics are involved, verify them from primary sources or source notes.

Create a short internal source map:

```text
Manuscript: path/to/main.tex
Current PDF: path/to/main.pdf
Primary result table/artifact: ...
Legacy/appendix-only artifacts: ...
External baseline sources: ...
Known forbidden labels or stale claims: ...
```

When the user gives a concrete path or repo URL, read it directly instead of asking for a summary.

### 2. Freeze an evidence contract

Use `references/evidence_and_claims.md` when the task involves metrics, baselines, or literature.

Minimum contract:

- Main claim: exactly what the paper is allowed to claim.
- Success signal: metrics or qualitative evidence that support the claim.
- Failure signal: independently defined evidence that weakens or limits the claim.
- Scope boundary: what the paper explicitly does not claim.
- Source of truth: exact files, tables, commits, or papers.

Do not retrofit the story after seeing inconvenient results. Convert negative evidence into honest scope, trade-off, or limitation only when the data actually supports that interpretation.

### 3. Rebuild the paper story before polishing prose

If the paper reads like an experiment report, first repair the narrative spine.

Preferred structure:

```text
problem bottleneck
-> why existing scoring/training/evaluation is under-specified
-> proposed formalism or mechanism as a necessary response
-> learning signal or diagnostic probe that exercises the mechanism
-> conservative readout / constraints that preserve known strengths
-> results, trade-offs, and limits
```

Avoid a component-addition story:

```text
baseline + module A + module B + regularizer C
```

Instead, explain why the mechanism and training signal multiply each other: the representation supplies the geometry; the hard examples or diagnostic probes shape the useful local boundary.

Use `references/narrative_patterns.md` for reusable framing patterns.

### 4. Related work: reconcile citations with experiments

When related work includes strong methods, check whether they appear in experiments. If not, add a fair boundary statement rather than hiding them.

A good boundary statement names the difference in:

- training scale;
- model size;
- data source;
- evaluation protocol;
- whether the method is full fine-tuning, pretraining, retrieval-time reranking, or scorer-only adaptation.

Do not compare as SOTA if protocols differ. Use captions such as:

```text
Contextual comparison rather than strict leaderboard.
```

### 5. Tables: reduce, regroup, and move audit material

Use `references/latex_tables_figures.md` for table triage.

Main text should contain only tables that support the main argument:

- primary result;
- fair contextual comparison;
- key ablation or sensitivity result;
- essential external validation.

Move or remove:

- legacy diagnostic pools;
- single-seed audits;
- stale result branches;
- raw filename-driven tables;
- tables that duplicate text.

Improve ugly tables by:

- shortening method names in headers and defining them in captions;
- grouping rows by semantic category;
- removing note columns when the caption can carry the note;
- using `booktabs`, `tabular*`, and controlled `\tabcolsep`;
- avoiding oversized `resizebox` unless the table cannot otherwise fit.

### 6. Figures: draw the story, not the implementation dump

Before specifying figures, write a figure contract:

```text
Figure 1: architecture/story-level mechanism
Figure 2: mathematical or causal mechanism
Figure 3: qualitative visualization / diagnostic cases
```

For each figure, specify:

- exact message;
- panels and flow;
- labels that are allowed;
- labels that are forbidden;
- numbers/cases that are verified;
- caption draft.

Do not draw unsupported mechanisms, hardware metaphors, or raw implementation labels.

### 7. LaTeX and PDF validation loop

After each meaningful edit:

1. Compile the PDF.
2. Check logs for fatal errors, undefined references/citations, overfull boxes, and suspicious warnings.
3. Render relevant pages to images and inspect tables/figures visually.
4. Use `pdftotext` or grep to scan for forbidden strings.
5. Confirm table/figure numbering after removals.

Run the bundled audit script for a fast first pass:

```bash
python3 scripts/audit_latex_paper.py path/to/main.tex --log path/to/build.log
```

The script is not a substitute for visual PDF inspection.

### 8. Final response format

When reporting back to the user, be concrete:

```text
Changed:
- file/path: what changed and why

Verified:
- compile status
- page count
- no undefined references/citations
- no Table N / stale label / raw filename remains
- PDF pages visually checked

Remaining risk:
- any claim needing more evidence
- any table/figure still too dense
```

Keep the answer short unless the user asks for detailed explanation.
