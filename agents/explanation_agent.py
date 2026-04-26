# agents/explanation_agent.py


class ExplanationAgent:
    """
    Takes the raw scoring result from ScoringAgent and
    structures it into a clear, explainable breakdown
    for display in the Streamlit UI.
    """

    def run(
        self,
        scoring_result: dict,
        retrieved_docs: list,
        ontology_result: dict,
    ) -> dict:
        """
        Enriches the scoring result with additional context
        from retrieval and ontology for full explainability.
        """
        criteria = scoring_result.get("criteria_scores", [])
        total = scoring_result.get("total", 0)

        explained_criteria = []
        for c in criteria:
            awarded = c.get("awarded", 0)
            max_m = c.get("max", 4)
            pct = (awarded / max_m * 100) if max_m > 0 else 0

            explained_criteria.append(
                {
                    "criterion": c.get("criterion", "Unknown"),
                    "awarded": awarded,
                    "max": max_m,
                    "percentage": round(pct),
                    "evidence": c.get("evidence", "No evidence provided."),
                    "badge": self._badge(awarded, max_m),
                }
            )

        entity_list = ontology_result.get("entity_names", [])
        onto_note = ""
        if entity_list:
            onto_note = (
                f"Ontology verification confirmed {len(entity_list)} historical "
                f"entities: **{', '.join(entity_list[:6])}**."
            )

        sources = list({d.get("source", "unknown") for d in retrieved_docs})

        return {
            "total": total,
            "max_possible": 20,
            "percentage": round(total / 20 * 100),
            "grade": self._grade(total),
            "criteria": explained_criteria,
            "overall_comment": scoring_result.get("overall_comment", ""),
            "strengths": scoring_result.get("strengths", ""),
            "improvements": scoring_result.get("improvements", ""),
            "ontology_note": onto_note,
            "rag_sources": sources,
            "entity_names": entity_list,
            "error": scoring_result.get("error", None),
        }

    def _badge(self, awarded: int, max_m: int) -> str:
        if max_m == 0:
            return "neutral"
        pct = awarded / max_m
        if pct >= 0.75:
            return "good"
        if pct >= 0.4:
            return "partial"
        return "poor"

    def _grade(self, total: int) -> str:
        if total >= 18:
            return "A+ (Distinction)"
        if total >= 16:
            return "A (Excellent)"
        if total >= 14:
            return "B (Good)"
        if total >= 10:
            return "C (Average)"
        if total >= 6:
            return "D (Below Average)"
        return "F (Fail)"
