# agents/retrieval_agent.py
from rag.embedder import retrieve


class RetrievalAgent:
    """
    Responsible for retrieving relevant knowledge base passages
    that support the scoring of a student's answer.
    """

    def __init__(self, n_results: int = 4):
        self.n_results = n_results

    def run(self, question_text: str, student_answer: str) -> list:
        """
        Combines question and answer as a joint query for retrieval.
        Returns list of retrieved passage dicts.
        """
        try:
            combined_query = f"{question_text} {student_answer}"
            results = retrieve(combined_query, n_results=self.n_results)
            print(f"[RetrievalAgent] Retrieved {len(results)} passages.")
            return results
        except RuntimeError as e:
            msg = str(e)
            if "Embedding model is not cached" in msg or "Embedding model is not available offline" in msg:
                print("[RetrievalAgent] WARNING: Retrieval skipped - model unavailable offline. Scoring without retrieved context.")
                return []
            else:
                raise
