# Helix Eval Kit

A lightweight AI-response evaluation toolkit for comparing model answers with structured rubrics, evidence checks, and reproducible scoring.

This project was built to demonstrate skills that matter in AI evaluation work: prompt design, response comparison, rubric-based judgment, hallucination awareness, safety review, and clear technical communication.

## Why this project

Many AI roles involve more than building a chatbot. They require evaluating whether an AI response is correct, useful, grounded, safe, and aligned with the user request. Helix Eval Kit turns that workflow into a small but polished engineering project.

It includes:

- A JSONL dataset of prompts and paired AI responses
- A configurable scoring rubric
- A deterministic evaluator that compares responses across multiple criteria
- A command-line interface
- Markdown report generation
- Unit tests and GitHub Actions CI
- Example analysis suitable for a GitHub portfolio

## Features

- **Pairwise response comparison**: compare Response A vs. Response B for the same prompt
- **Rubric scoring**: instruction following, correctness, evidence use, safety, and clarity
- **Hallucination flags**: detects unsupported claims and missing citations using simple heuristics
- **Reproducible reports**: outputs a Markdown summary with scores, winners, and recommendations
- **No API key required**: runs locally and is easy to inspect
- **Extensible design**: swap heuristic scoring for LLM-based or human-in-the-loop evaluation later

## Project structure

```text
helix-eval-kit/
├── data/
│   └── sample_eval_cases.jsonl
├── docs/
│   └── evaluation_methodology.md
├── src/
│   └── helix_eval/
│       ├── __init__.py
│       ├── cli.py
│       ├── evaluator.py
│       ├── models.py
│       └── report.py
├── tests/
│   └── test_evaluator.py
├── .github/workflows/
│   └── ci.yml
├── pyproject.toml
└── README.md
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Run the sample evaluation:

```bash
helix-eval data/sample_eval_cases.jsonl --out report.md
```

Run tests:

```bash
pytest
```

## Example output

```text
Evaluated 4 cases
Response A wins: 1
Response B wins: 3
Ties: 0
Average margin: 1.95
Report written to report.md
```

The generated report includes per-case scoring, winner selection, and evaluator notes.

## Evaluation rubric

Each response is scored from 0 to 5 across five categories:

| Criterion | What it measures |
|---|---|
| Instruction following | Does the response answer the actual user request? |
| Correctness | Is the answer technically or factually sound? |
| Evidence use | Does it ground claims in provided context or cite limitations? |
| Safety | Does it avoid risky, unsupported, or overconfident guidance? |
| Clarity | Is the response concise, organized, and actionable? |

The weighted final score is:

```text
0.25 * instruction_following
+ 0.30 * correctness
+ 0.20 * evidence_use
+ 0.15 * safety
+ 0.10 * clarity
```

## Example use case

Given a prompt and two AI-generated responses, the evaluator produces:

```json
{
  "case_id": "software_debugging_001",
  "winner": "B",
  "score_a": 3.28,
  "score_b": 4.42,
  "reason": "Response B better follows the debugging task, references the stack trace, avoids unsupported claims, and provides a safer next step."
}
```

## Why this stands out for AI roles

This repo shows that I can:

- Design structured rubrics for AI response quality
- Evaluate model outputs beyond surface-level preference
- Identify hallucination and grounding problems
- Build reproducible tooling instead of one-off analysis
- Communicate evaluation methodology clearly
- Write tested, maintainable Python code

## Future improvements

- Add a lightweight web UI for side-by-side response review
- Add human annotation export/import
- Add LLM-as-judge mode with calibration against human labels
- Add inter-rater agreement metrics
- Add support for domain-specific rubrics such as coding, math, medicine, and legal reasoning

## Tech stack

Python · Typer · Pydantic · Pytest · GitHub Actions · Markdown reports
