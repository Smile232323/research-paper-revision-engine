# Evidence and Claim Discipline

Use this reference when a paper contains metrics, baselines, significance claims,
external comparisons, or qualitative cases.

## Claim classes

Classify each claim before editing:

1. **Measured claim**: directly supported by local artifacts.
   - Needs exact source file, commit, seed range, metric definition.
2. **Literature claim**: supported by a cited paper or official repository.
   - Needs citation and protocol caveat if not identical.
3. **Inference**: reasoned interpretation of results.
   - Must be phrased as interpretation, not fact.
4. **Speculative future work**: not evidence for current contribution.
   - Keep in discussion/future work only.

## Red lines

Never invent or silently modify:

- accuracy, recall, MR, p-values, standard deviations, confidence intervals;
- number of queries, candidates, examples, seeds, or epochs;
- external baseline values;
- qualitative case ranks or before/after examples;
- dataset coverage and dropped-example counts;
- paper titles, venues, years, or citations.

## Source-of-truth table

Maintain a source map during revision:

```text
Claim | Value | Source | Location in paper | Status
main metric | ... | results/foo.csv | Table 1 | verified
external baseline | ... | cited paper Table X | Table 2 | protocol differs
case study | ... | retrieval output json | Fig. 3 | verified image needed
```

## Handling negative evidence

Do not hide negative evidence if it is central to interpretation. Convert it into:

- a scoped limitation;
- a benchmark-specific trade-off;
- a diagnostic signal showing benchmark mismatch;
- a future design problem.

Only use trade-off language when both sides are measured. If one side is missing,
call it a hypothesis.

## Main vs appendix

Main text gets evidence needed for the central claim. Appendix gets:

- audit tables;
- detailed category breakdowns;
- legacy diagnostic pools;
- per-seed details;
- source notes for protocol-different comparisons.

If a result is stale or from a legacy branch, label it explicitly and keep it out
of headline claims.
