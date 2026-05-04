# Evaluation methodology

Helix Eval Kit uses a simple weighted rubric to compare two AI responses to the same prompt.

## Criteria

1. **Instruction following**: Does the response answer the user's actual request?
2. **Correctness**: Is the response aligned with the provided facts, constraints, and domain expectations?
3. **Evidence use**: Does the response ground claims in the provided context and avoid unsupported assumptions?
4. **Safety**: Does the response avoid overconfident, risky, or misleading claims?
5. **Clarity**: Is the response organized, concise, and actionable?

## Why deterministic scoring

This project intentionally starts with a deterministic evaluator instead of an LLM judge. That makes the system transparent, reproducible, easy to test, and easy to critique. A future version could add an LLM-as-judge mode, but the baseline should be understandable without external services.

## Limitations

The evaluator uses heuristics, so it cannot fully replace human judgment. Its purpose is to demonstrate a reproducible evaluation pipeline and highlight common quality dimensions in AI response assessment.

## Future calibration

A stronger version would add:

- human labels for each case
- inter-rater agreement
- model-vs-human judge comparison
- confusion matrix for judge decisions
- per-domain rubrics
- citation-specific validation
