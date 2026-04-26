# agents/scoring_agent.py
import json

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "gemma3:latest"


class ScoringAgent:
    """
    Sends the student answer, marking guide, retrieved context,
    and ontology hits to OLLAMA for structured scoring.
    """

    def __init__(self, model: str = OLLAMA_MODEL):
        self.model = model

    def run(
        self,
        question: dict,
        student_answer: str,
        retrieved_docs: list,
        ontology_result: dict,
    ) -> dict:
        """
        Builds prompt and calls OLLAMA. Returns parsed JSON scoring result.
        Falls back to error dict on failure.
        """
        context = self._format_context(retrieved_docs)
        onto_summary = ontology_result.get("summary", "")
        entity_names = ", ".join(ontology_result.get("entity_names", []))
        marking_guide_text = self._format_guide(question["marking_guide"])

        prompt = f"""You are a VERY STRICT and DEMANDING examiner for Ancient Sri Lankan History (Anuradhapura Period). Award marks ONLY for specific, accurate, and well-explained content. Do NOT award marks for vague or generic statements.

QUESTION TOPIC: {question['topic']}
QUESTION: {question['sinhala']}

STUDENT'S ANSWER:
{student_answer}

RETRIEVED HISTORICAL CONTEXT:
{context}

ONTOLOGY CHECK - Recognized historical entities in student answer:
{onto_summary}
Entities found: {entity_names if entity_names else 'None'}

MARKING GUIDE (total = 20 marks):
{marking_guide_text}

STRICT GRADING INSTRUCTIONS:
- MAXIMUM 4 marks per criterion. Full marks (4/4) requires excellent, detailed, specific answer.
- 4 marks: Excellent - detailed, specific answer with multiple historical facts and proper explanation.
- 3 marks: Good - most key points covered but missing some important details.
- 2 marks: Basic - touches on topic but lacks depth, examples, or specific facts.
- 1 mark: Minimal - very vague, mostly generic statements, barely relevant.
- 0 marks: Does not address criterion or is completely wrong/irrelevant.
- STRICT: Do NOT reward vague statements like "it was important" without specific supporting facts.
- Do NOT give partial credit for uncertain or tentative statements.
- Base all scoring on the student's actual words and the retrieved context.
- Mention of recognized historical entities supports accuracy but does NOT guarantee high marks.
- If student contradicts historical facts, deduct marks heavily.
- Generic statements without supporting details = MAXIMUM 1 mark per criterion.

Respond ONLY with valid JSON in this exact format (no other text):
{{
  "criteria_scores": [
    {{
      "criterion": "exact criterion name from marking guide",
      "awarded": <integer marks awarded (0-4 ONLY)>,
      "max": <integer max marks for this criterion>,
      "evidence": "one sentence - be specific about what was missing or what was excellent"
    }}
  ],
  "total": <integer total out of 20>,
  "overall_comment": "2-3 sentence overall assessment",
  "strengths": "what was done well (or 'None' if minimal)",
  "improvements": "specific historical facts and details needed"
}}"""

        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.0, "num_predict": 1500},
                },
                timeout=300,
            )
            response.raise_for_status()
            payload = response.json()
            raw = payload.get("response", "")
            result = self._parse_json(raw)
            result = self._normalize_result(result, question.get("marking_guide", []))
            print(f"[ScoringAgent] Score: {result.get('total', '?')}/20")
            return result

        except requests.exceptions.ConnectionError:
            return self._ollama_error("OLLAMA is not running. Start it with: ollama serve")
        except requests.exceptions.Timeout:
            return self._ollama_error(
                "OLLAMA request timed out. Please retry or reduce model load."
            )
        except requests.exceptions.HTTPError as e:
            return self._ollama_error(f"OLLAMA HTTP error: {e}")
        except requests.exceptions.RequestException as e:
            return self._ollama_error(f"OLLAMA request failed: {e}")
        except Exception as e:
            return self._ollama_error(str(e))

    def _format_context(self, docs: list) -> str:
        if not docs:
            return "No context retrieved."
        parts = []
        for i, d in enumerate(docs, 1):
            source = d.get("source", "unknown")
            text = d.get("text", "")
            parts.append(f"[Source {i} - {source}]: {text[:400]}")
        return "\n\n".join(parts)

    def _format_guide(self, guide: list) -> str:
        lines = []
        for item in guide:
            lines.append(
                f"- {item['criterion']} ({item['max_marks']} marks): {item['description']}"
            )
        return "\n".join(lines)

    def _parse_json(self, raw: str) -> dict:
        """Extract and parse JSON from OLLAMA response."""
        raw = (raw or "").strip()
        if raw.startswith("```"):
            raw = raw.strip("`")
            raw = raw.replace("json\n", "", 1)
        start = raw.find("{")
        end = raw.rfind("}") + 1
        if start == -1 or end == 0:
            return self._ollama_error("Could not parse JSON from model response.")
        try:
            return json.loads(raw[start:end])
        except json.JSONDecodeError:
            return self._ollama_error("JSON parse error in model response.")

    def _normalize_result(self, parsed: dict, marking_guide: list) -> dict:
        """Normalize, clamp, and recompute scores to keep output consistent and safe."""
        if parsed.get("error"):
            return parsed

        guide_by_name = {
            item.get("criterion", ""): item.get("max_marks", 0) for item in marking_guide
        }
        parsed_items = parsed.get("criteria_scores", [])
        parsed_map = {
            item.get("criterion", ""): item
            for item in parsed_items
            if isinstance(item, dict) and item.get("criterion")
        }

        normalized_items = []
        recomputed_total = 0
        for guide_item in marking_guide:
            criterion = guide_item.get("criterion", "")
            max_marks = int(guide_item.get("max_marks", 0))
            item = parsed_map.get(criterion, {})

            awarded_raw = item.get("awarded", 0)
            try:
                awarded = int(round(float(awarded_raw)))
            except (TypeError, ValueError):
                awarded = 0

            awarded = max(0, min(awarded, max_marks))
            evidence = str(item.get("evidence", "")).strip() or "No evidence provided."

            normalized_items.append(
                {
                    "criterion": criterion,
                    "awarded": awarded,
                    "max": max_marks,
                    "evidence": evidence,
                }
            )
            recomputed_total += awarded

        parsed["criteria_scores"] = normalized_items
        parsed["total"] = max(0, min(recomputed_total, sum(guide_by_name.values())))
        parsed["overall_comment"] = str(parsed.get("overall_comment", "")).strip()
        parsed["strengths"] = str(parsed.get("strengths", "")).strip()
        parsed["improvements"] = str(parsed.get("improvements", "")).strip()
        return parsed

    def _ollama_error(self, msg: str) -> dict:
        return {
            "criteria_scores": [],
            "total": 0,
            "overall_comment": f"Scoring error: {msg}",
            "strengths": "",
            "improvements": "",
            "error": msg,
        }
