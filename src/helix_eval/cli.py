from __future__ import annotations

import json
from pathlib import Path

import typer

from helix_eval.evaluator import evaluate_case, summarize
from helix_eval.models import EvalCase
from helix_eval.report import render_report

app = typer.Typer(help="Evaluate paired AI responses with a structured rubric.")


@app.command()
def main(
    input_path: Path = typer.Argument(..., help="Path to JSONL evaluation cases."),
    out: Path = typer.Option(Path("report.md"), "--out", "-o", help="Markdown report path."),
) -> None:
    """Run the evaluator and write a Markdown report."""
    cases = load_cases(input_path)
    results = [evaluate_case(case) for case in cases]
    report = render_report(results)
    out.write_text(report, encoding="utf-8")

    summary = summarize(results)
    typer.echo(f"Evaluated {summary['cases']} cases")
    typer.echo(f"Response A wins: {summary['wins_a']}")
    typer.echo(f"Response B wins: {summary['wins_b']}")
    typer.echo(f"Ties: {summary['ties']}")
    typer.echo(f"Average margin: {summary['average_margin']}")
    typer.echo(f"Report written to {out}")


def load_cases(path: Path) -> list[EvalCase]:
    cases: list[EvalCase] = []
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            try:
                cases.append(EvalCase.model_validate(json.loads(line)))
            except Exception as exc:  # pragma: no cover
                raise ValueError(f"Invalid JSONL case on line {line_number}: {exc}") from exc
    return cases


if __name__ == "__main__":
    app()
