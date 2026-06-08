# Narrative Patterns for Research Paper Revision

Use this reference when a manuscript feels like an experiment report, a bag of
modules, or a defensive response to reviewer concerns.

## Convert A+B into mechanism x signal

Weak story:

```text
We add module A, hard negatives B, regularizer C, and improve metric D.
```

Stronger story:

```text
The task fails because geometry X is under-specified. Mechanism A supplies the
missing degree of freedom. Diagnostic signal B selectively pressures that degree
of freedom. Conservative readout C preserves the base model's known strengths.
```

## Formalism without gimmick

When a paper uses a loaded concept (quantum, causal, Bayesian, topology,
neurosymbolic, world model), force the text to answer:

- Is this a hardware/physical claim or a mathematical formalism?
- Which operation exactly uses the formalism?
- What does the formalism buy that a simpler view lacks?
- What does the paper explicitly not claim?

Prefer precise terms over ornamental terms. Keep metaphors subordinate to
formulas and measured behavior.

## Reframe fast adaptation

Avoid defensive wording:

```text
The model overfits quickly.
The best result appears early.
Long training degrades performance.
```

Use only if evidence supports it and the paper needs it. Otherwise prefer:

```text
Because the base representation already supplies a strong global prior, the
lightweight scorer performs local calibration with high sample efficiency.
Checkpoint selection is validation-guided at the step level.
```

Do not deny real failure. If prolonged training is evaluated and harmful, either
omit if not central or report honestly as an optimization boundary.

## Reframe small diagnostic sets

Weak defense:

```text
The test set is small.
```

Stronger scoped framing:

```text
The diagnostic pool controls global semantic shortcuts and concentrates the
decision on fine-grained structural binding. It is not a replacement for broad
retrieval evaluation, so the main result should also report full-candidate or
standard benchmark behavior when available.
```

## Pareto trade-off language

Use Pareto/trade-off language only when the paper reports both gains and costs.
Name the axes explicitly:

- clean/global retrieval vs compositional discrimination;
- lexical robustness vs visually mined hard negatives;
- compute budget vs full fine-tuning performance;
- local calibration vs broad pretraining.

Avoid claiming universal improvement when any external benchmark decreases.
