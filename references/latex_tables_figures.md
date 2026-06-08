# LaTeX Tables, Figures, and Formatting Checks

Use this reference when cleaning a LaTeX research paper for submission.

## Table triage

Ask for every table:

1. Does it support the main claim directly?
2. Is it needed in the main text, or can it move to appendix?
3. Does it duplicate a paragraph?
4. Does it expose raw file names, legacy branch names, or implementation labels?
5. Would a reviewer understand the protocol from caption and notes?

Main-paper table budget should be small. Prefer one strong primary table over
many near-duplicate diagnostics.

## Fixing ugly tables

Use these moves first:

- shorten headers and define abbreviations in the caption;
- group rows with semantic labels rather than repeated long strings;
- remove verbose note columns;
- use `booktabs` rules, not vertical lines;
- use `tabular*` with `@{\extracolsep{\fill}}` for balanced width;
- reduce `\tabcolsep` slightly before using `resizebox`;
- bold only the numbers that matter for the claim.

Avoid using `resizebox{\textwidth}{!}` as the default solution. It often makes
papers look like spreadsheets.

## Figure contracts

For each figure, define:

```text
Figure number:
Purpose:
Main message:
Panels:
Allowed labels:
Forbidden labels:
Verified numbers/cases:
Caption:
```

Figures should explain the story and mechanism, not dump code modules.

## PDF validation checklist

After compiling:

- no fatal LaTeX errors;
- no undefined references;
- no undefined citations;
- no overfull boxes in visible text/table areas;
- table numbering is continuous after removals;
- removed tables do not appear in PDF text;
- captions fit and do not wrap awkwardly;
- appendix starts cleanly;
- final PDF page count is known;
- visually inspect rendered pages containing dense tables/figures.

Useful commands:

```bash
pdflatex -interaction=nonstopmode main.tex > build1.log
bibtex main > bib.log
pdflatex -interaction=nonstopmode main.tex > build2.log
pdflatex -interaction=nonstopmode main.tex > build3.log

grep -n "Overfull\|Undefined\|Warning\|Error\|Missing" build3.log
pdftotext main.pdf - | grep "Table 8\|raw_label\|forbidden_string"
pdftoppm -png -r 150 main.pdf tmp/pdfs/check
```
