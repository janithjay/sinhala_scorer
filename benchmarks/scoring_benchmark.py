"""
Simple scoring benchmark runner for Sinhala History Scorer.

Runs a few fixed answers and verifies total scores are inside expected ranges.
This helps validate strict grading behavior after prompt/model changes.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.orchestrator import OrchestratorAgent


BENCHMARK_CASES = [
    {
        "name": "Q1-poor-answer",
        "question_id": "Q1",
        "answer": "අනුරාධපුරය වැදගත් ය. ඒක හොඳ රාජධානියක්. බෞද්ධ ආගම තිබුණා.",
        "expected_min": 0,
        "expected_max": 8,
    },
    {
        "name": "Q1-medium-answer",
        "question_id": "Q1",
        "answer": (
            "අනුරාධපුරය ශ්‍රී ලංකාවේ මුල් ප්‍රධාන රාජධානියකි. "
            "මෙය උතුරු මැද භූමියේ පිහිටා මල්වතු ඔය අසල තිබුණා. "
            "දේවානම්පිය තිස්ස සමයේ බෞද්ධ ආගම ව්‍යාප්ත විය. "
            "දුටුගැමුණු රජු සමයේ රුවන්වැලිසාය වැනි විශාල නිර්මාණ බිහි විය."
        ),
        "expected_min": 8,
        "expected_max": 15,
    },
    {
        "name": "Q1-strong-answer",
        "question_id": "Q1",
        "answer": (
            "අනුරාධපුර රාජධානිය ක්‍රි.පූ. 4 වන සියවසේ පමණ ආරම්භ වූ ශ්‍රී ලංකාවේ ප්‍රථම දිගුකාලීන ප්‍රධාන රාජධානියකි. "
            "භූගෝලීය වශයෙන් එය උතුරු මැද තලාවේ, මල්වතු ඔය ආශ්‍රිතව පිහිටා ජලය හා කෘෂිකර්මාන්තය සඳහා ඉතා සුදුසු විය. "
            "දේශපාලනික වශයෙන් රාජාධිපති ක්‍රමය, රාජ මාලිගා සංකීර්ණය හා පරිපාලන ව්‍යුහයක් ක්‍රියාත්මක විය. "
            "දේවානම්පිය තිස්ස සමයේ මිහිඳු මහ රහතන් වහන්සේගේ පැමිණීමෙන් බෞද්ධ සංස්කෘතිය ශක්තිමත් වූ අතර ශ්‍රී මහා බෝධිය රෝපණය විය. "
            "දුටුගැමුණු සමයේ රුවන්වැලිසාය, පසුව ජේතවනාරාමය වැනි දාගැබ් හා විහාර නිර්මාණය විය. "
            "අද UNESCO උරුම නගරයක් ලෙස අනුරාධපුරය ඓතිහාසික හා සංස්කෘතික වටිනාකම රැකගෙන සිටී."
        ),
        "expected_min": 14,
        "expected_max": 20,
    },
]


def run_benchmark() -> int:
    orchestrator = OrchestratorAgent()
    passed = 0

    print("=" * 72)
    print("SCORING BENCHMARK")
    print("=" * 72)

    for case in BENCHMARK_CASES:
        result = orchestrator.run(case["question_id"], case["answer"])
        total = int(result.get("total", 0))
        min_score = case["expected_min"]
        max_score = case["expected_max"]
        ok = min_score <= total <= max_score
        passed += int(ok)

        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {case['name']}: got {total}/20, "
            f"expected {min_score}-{max_score}"
        )

    print("-" * 72)
    print(f"Passed {passed}/{len(BENCHMARK_CASES)} benchmark cases")
    print("=" * 72)

    return 0 if passed == len(BENCHMARK_CASES) else 1


if __name__ == "__main__":
    raise SystemExit(run_benchmark())
