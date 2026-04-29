"""
Evaluation script: Run test answers through the orchestrator and measure accuracy.
Usage: python evaluate_model.py
"""

import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from agents.orchestrator import OrchestratorAgent
from test_answers_clean import TEST_CASES_CLEAN as TEST_CASES


def parse_score_range(score_str: str) -> tuple:
    """Parse expected score range like '15-18' into (min, max)."""
    parts = score_str.split("-")
    return int(parts[0]), int(parts[1])


def score_is_in_range(actual_score: int, expected_range: str) -> bool:
    """Check if actual score falls within expected range."""
    min_score, max_score = parse_score_range(expected_range)
    return min_score <= actual_score <= max_score


def run_evaluation():
    """Run all test cases and report results."""
    print("\n" + "=" * 80)
    print("SINHALA SCORER MODEL EVALUATION")
    print("=" * 80)
    print(f"Total Test Cases: {len(TEST_CASES)}\n")

    orchestrator = OrchestratorAgent()
    results = []
    passed = 0
    failed = 0

    for test_id, test_data in TEST_CASES.items():
        question_id = test_data["question_id"]
        answer = test_data["answer"]
        expected_score_range = test_data["expected_score"]
        expected_min, expected_max = parse_score_range(expected_score_range)
        reason = test_data["reason"]

        print(f"\n[{test_id}]")
        print(f"  Question: {question_id}")
        print(f"  Category: {test_id.split('_')[1:]} ")
        print(f"  Expected: {expected_score_range}/20")
        print(f"  Reason: {reason}")

        try:
            result = orchestrator.run(question_id, answer)
            actual_score = result.get("total", 0)
            percentage = result.get("percentage", 0)
            grade = result.get("grade", "-")

            is_correct = score_is_in_range(actual_score, expected_score_range)

            print(f"  Actual: {actual_score}/20 ({percentage}% - Grade {grade})")

            if is_correct:
                print(f"  ✓ PASS")
                passed += 1
            else:
                print(f"  ✗ FAIL (Expected {expected_min}-{expected_max}, got {actual_score})")
                failed += 1

            # Store detailed results
            results.append({
                "test_id": test_id,
                "question_id": question_id,
                "expected_range": expected_score_range,
                "actual_score": actual_score,
                "percentage": percentage,
                "grade": grade,
                "passed": is_correct,
                "criteria": [
                    {
                        "criterion": c.get("criterion"),
                        "awarded": c.get("awarded"),
                        "max": c.get("max"),
                        "percentage": c.get("percentage"),
                    }
                    for c in result.get("criteria", [])
                ],
            })

        except Exception as e:
            print(f"  ✗ ERROR: {str(e)}")
            failed += 1
            results.append({
                "test_id": test_id,
                "question_id": question_id,
                "error": str(e),
                "passed": False,
            })

    # Summary
    print("\n" + "=" * 80)
    print("EVALUATION SUMMARY")
    print("=" * 80)
    print(f"Total: {len(TEST_CASES)}")
    print(f"Passed: {passed} ✓")
    print(f"Failed: {failed} ✗")
    accuracy = (passed / len(TEST_CASES) * 100) if TEST_CASES else 0
    print(f"Accuracy: {accuracy:.1f}%")
    print("=" * 80)

    # Breakdown by question
    print("\nBREAKDOWN BY QUESTION:")
    questions = {}
    for result in results:
        qid = result.get("question_id")
        if qid not in questions:
            questions[qid] = {"passed": 0, "total": 0}
        questions[qid]["total"] += 1
        if result.get("passed"):
            questions[qid]["passed"] += 1

    for qid in sorted(questions.keys()):
        p = questions[qid]["passed"]
        t = questions[qid]["total"]
        pct = (p / t * 100) if t > 0 else 0
        print(f"  {qid}: {p}/{t} ({pct:.0f}%)")

    # Breakdown by category
    print("\nBREAKDOWN BY ANSWER TYPE:")
    categories = {}
    for test_id, test_data in TEST_CASES.items():
        category = "_".join(test_id.split("_")[1:])
        if category not in categories:
            categories[category] = {"passed": 0, "total": 0}
        categories[category]["total"] += 1
        passed_result = next((r for r in results if r.get("test_id") == test_id), {})
        if passed_result.get("passed"):
            categories[category]["passed"] += 1

    for cat in sorted(categories.keys()):
        p = categories[cat]["passed"]
        t = categories[cat]["total"]
        pct = (p / t * 100) if t > 0 else 0
        print(f"  {cat}: {p}/{t} ({pct:.0f}%)")

    # Save detailed results to JSON
    results_file = Path(__file__).parent / "evaluation_results.json"
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(
            {
                "summary": {
                    "total": len(TEST_CASES),
                    "passed": passed,
                    "failed": failed,
                    "accuracy": f"{accuracy:.1f}%",
                },
                "results": results,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    print(f"\nDetailed results saved to: {results_file}")


if __name__ == "__main__":
    run_evaluation()
