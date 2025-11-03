from llm_auto_drafter_mvp.configuration import load_settings
from llm_auto_drafter_mvp.evaluation.harness import evaluate_file


def test_evaluation_harness_scores_sample_scenarios(tmp_path):
    sample = tmp_path / "scenarios.json"
    sample.write_text(
        '[{"name": "ok", "ground_truth": "pricing", "draft": "pricing details", "policy_flags": []},'
        ' {"name": "ok2", "ground_truth": "refund", "draft": "refund policy", "policy_flags": []}]'
    )

    scorecard = evaluate_file(sample)
    settings = load_settings()

    assert 0 <= scorecard.accuracy <= 1
    assert scorecard.passed(
        accuracy_threshold=settings.evaluation.accuracy_threshold,
        policy_threshold=settings.evaluation.policy_threshold,
        hallucination_threshold=0.2,
    )
