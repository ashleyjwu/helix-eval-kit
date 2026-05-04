from helix_eval.evaluator import evaluate_case, summarize
from helix_eval.models import EvalCase


def test_evaluator_prefers_grounded_debugging_response() -> None:
    case = EvalCase(
        case_id="debug_test",
        domain="software engineering",
        prompt="Debug a KeyError caused by a changed API payload.",
        context="The payload changed from user_id to subject. The code still reads payload['user_id'].",
        response_a="Restart the database. This is definitely a database issue.",
        response_b=(
            "The likely issue is a payload contract mismatch because the context says the field "
            "changed from user_id to subject while the code still reads payload['user_id']. "
            "Verify the payload, update the parser, and add a regression test."
        ),
        ideal_traits=["contract mismatch", "subject", "payload['user_id']", "regression test"],
    )

    result = evaluate_case(case)

    assert result.winner == "B"
    assert result.total_b > result.total_a
    assert result.score_b.evidence_use >= result.score_a.evidence_use


def test_summarize_counts_winners() -> None:
    case = EvalCase(
        case_id="ml_test",
        domain="machine learning",
        prompt="Evaluate model quality on an imbalanced dataset.",
        context="Accuracy is insufficient. Use precision, recall, F1, and a baseline.",
        response_a="Accuracy is enough and this is guaranteed to be production ready.",
        response_b="Accuracy may be misleading. Compare against a baseline and inspect precision, recall, and F1.",
        ideal_traits=["baseline", "precision", "recall", "F1"],
    )

    summary = summarize([evaluate_case(case)])

    assert summary["cases"] == 1
    assert summary["wins_b"] == 1
