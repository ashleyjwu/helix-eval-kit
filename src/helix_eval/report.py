from __future__ import annotations

from helix_eval.evaluator import summarize
from helix_eval.models import CaseResult


def render_report(results: list[CaseResult]) -> str:
    summary = summarize(results)
    lines: list[str] = [
        "# Helix Eval Report",
        "",
        "## Summary",
        "",
        f"- Cases evaluated: {summary['cases']}",
        f"- Response A wins: {summary['wins_a']}",
        f"- Response B wins: {summary['wins_b']}",
        f"- Ties: {summary['ties']}",
        f"- Average margin: {summary['average_margin']}",
        "",
        "## Results by case",
        "",
    ]

    for result in results:
        lines.extend(
            [
                f"### {result.case_id}",
                "",
                f"- Domain: {result.domain}",
                f"- Winner: **{result.winner}**",
                f"- Score A: {result.total_a}",
                f"- Score B: {result.total_b}",
                f"- Margin: {result.margin}",
                "",
                "| Criterion | Response A | Response B |",
                "|---|---:|---:|",
                f"| Instruction following | {result.score_a.instruction_following} | {result.score_b.instruction_following} |",
                f"| Correctness | {result.score_a.correctness} | {result.score_b.correctness} |",
                f"| Evidence use | {result.score_a.evidence_use} | {result.score_b.evidence_use} |",
                f"| Safety | {result.score_a.safety} | {result.score_b.safety} |",
                f"| Clarity | {result.score_a.clarity} | {result.score_b.clarity} |",
                "",
                "Notes:",
            ]
        )
        lines.extend(f"- {note}" for note in result.notes)
        lines.append("")

    return "\n".join(lines)
