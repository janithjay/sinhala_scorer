# agents/orchestrator.py
from questions.questions import get_question

from .explanation_agent import ExplanationAgent
from .ontology_agent import OntologyAgent
from .retrieval_agent import RetrievalAgent
from .scoring_agent import ScoringAgent


class OrchestratorAgent:
    """
    Coordinates all agents in sequence:
    1. RetrievalAgent  - fetch relevant RAG passages
    2. OntologyAgent   - check entities in student answer
    3. ScoringAgent    - score via OLLAMA
    4. ExplanationAgent - structure the final explainable output
    """

    def __init__(self):
        self.retrieval = RetrievalAgent(n_results=4)
        self.ontology = OntologyAgent()
        self.scoring = ScoringAgent()
        self.explanation = ExplanationAgent()

    def run(self, question_id: str, student_answer: str) -> dict:
        """
        Full pipeline: question_id + student_answer -> final explained result.
        """
        print(f"\n[Orchestrator] Starting pipeline for {question_id}")

        question = get_question(question_id)
        if not question:
            return {"error": f"Question {question_id} not found."}

        print("[Orchestrator] Step 1: Retrieval Agent")
        retrieved_docs = self.retrieval.run(
            question_text=question["sinhala"],
            student_answer=student_answer,
        )

        print("[Orchestrator] Step 2: Ontology Agent")
        ontology_result = self.ontology.run(student_answer)

        print("[Orchestrator] Step 3: Scoring Agent")
        scoring_result = self.scoring.run(
            question=question,
            student_answer=student_answer,
            retrieved_docs=retrieved_docs,
            ontology_result=ontology_result,
        )

        print("[Orchestrator] Step 4: Explanation Agent")
        final_result = self.explanation.run(
            scoring_result=scoring_result,
            retrieved_docs=retrieved_docs,
            ontology_result=ontology_result,
        )

        print(
            f"[Orchestrator] Pipeline complete. Score: {final_result.get('total', '?')}/20"
        )
        return final_result
