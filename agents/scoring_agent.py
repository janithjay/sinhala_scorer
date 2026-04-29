# agents/scoring_agent.py
import json
import re

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "gemma4:e4b"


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

        prompt = f"""You are a fair and precise examiner for Ancient Sri Lankan History (Anuradhapura Period). Award marks for answers that are factually correct, relevant, and clearly explain the historical meaning.

QUESTION TOPIC: {question['topic']}
QUESTION: {question['sinhala']}

STUDENT'S ANSWER:
{student_answer}

RETRIEVED HISTORICAL CONTEXT:
{context}

ONTOLOGY CHECK - Recognized historical entities:
{onto_summary}
Entities found: {entity_names if entity_names else 'None'}

MARKING GUIDE (total = 20 marks):
{marking_guide_text}

GRADING INSTRUCTIONS:
- MAXIMUM 4 marks per criterion. Full marks requires excellent, detailed, specific answer.
- 4 marks: Excellent - detailed with multiple historical facts
- 3 marks: Good - most key points covered correctly
- 2 marks: Basic - relevant and factually correct but lacking depth
- 1 mark: Minimal - some relevant facts mentioned
- 0 marks: Does not address criterion or is factually incorrect
- Use retrieved context as supporting evidence
- ALL response text must be in PURE SINHALA (සිංහල) for evidence, comment, strengths, improvements

Respond ONLY with valid JSON. Keep all text fields CONCISE (1-2 sentences max). Do NOT truncate or cut off the JSON response:
{{
  "criteria_scores": [
    {{
      "criterion": "exact criterion name from marking guide",
      "awarded": <integer 0-4>,
      "max": <integer max marks>,
      "evidence": "one sentence in Sinhala"
    }}
  ],
  "total": <integer total out of 20>,
  "overall_comment": "2-3 sentence assessment in Sinhala",
  "strengths": "what was done well in Sinhala",
  "improvements": "needed historical facts in Sinhala"
}}"""

        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.0, "num_predict": 3000},  # Increased further to ensure complete responses
                },
                timeout=None,  # Wait indefinitely until OLLAMA returns a response
            )
            response.raise_for_status()
            payload = response.json()
            raw = payload.get("response", "")
            result = self._parse_json(raw)
            result = self._normalize_result(result, question.get("marking_guide", []))
            semantic_verdict = self._semantic_verify(
                question=question,
                student_answer=student_answer,
                retrieved_docs=retrieved_docs,
                current_result=result,
            )
            result = self._apply_semantic_verdict(result, semantic_verdict)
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
            parts.append(f"[Source {i} - {source}]: {text[:200]}")  # Reduced from 400 to 200 characters
        return "\n\n".join(parts)

    def _format_guide(self, guide: list) -> str:
        lines = []
        for item in guide:
            lines.append(
                f"- {item['criterion']} ({item['max_marks']} marks): {item['description']}"
            )
        return "\n".join(lines)

    def _normalize_label(self, label: str) -> str:
        text = str(label or "").strip().lower()
        text = re.sub(r"\s+", " ", text)
        return text

    def _parse_awarded(self, raw_awarded, default=0) -> int:
        if raw_awarded is None:
            return default
        if isinstance(raw_awarded, (int, float)):
            try:
                return int(round(float(raw_awarded)))
            except (TypeError, ValueError):
                return default
        text = str(raw_awarded).strip().lower()
        if not text:
            return default
        if text.isdigit():
            return int(text)
        if "/" in text:
            left = text.split("/", 1)[0].strip()
            if left.isdigit():
                return int(left)
            try:
                return int(round(float(left)))
            except (TypeError, ValueError):
                return default
        match = re.search(r"(\d+(?:\.\d+)?)", text)
        if match:
            try:
                return int(round(float(match.group(1))))
            except (TypeError, ValueError):
                return default
        return default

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
        except json.JSONDecodeError as e:
            print(f"[DEBUG] JSON parse error: {e}")
            print(f"[DEBUG] Raw response: {raw}")
            print(f"[DEBUG] Extracted JSON: {raw[start:end]}")
            return self._ollama_error("JSON parse error in model response.")

    def _normalize_result(self, parsed: dict, marking_guide: list) -> dict:
        """Normalize, clamp, and recompute scores to keep output consistent and safe."""
        if parsed.get("error"):
            return parsed

        guide_by_name = {
            item.get("criterion", ""): item.get("max_marks", 0) for item in marking_guide
        }

        normalized_guide_map = {}
        for item in marking_guide:
            criterion = item.get("criterion", "")
            normalized_guide_map[self._normalize_label(criterion)] = criterion

        def match_criterion(name: str) -> str:
            if name in guide_by_name:
                return name
            normalized_name = self._normalize_label(name)
            if normalized_name in normalized_guide_map:
                return normalized_guide_map[normalized_name]

            for guide_norm, guide_name in normalized_guide_map.items():
                if guide_norm and (guide_norm in normalized_name or normalized_name in guide_norm):
                    return guide_name
            return ""

        parsed_items = parsed.get("criteria_scores", [])
        parsed_map = {}
        for item in parsed_items:
            if not isinstance(item, dict):
                continue
            raw_name = str(item.get("criterion", "")).strip()
            matched_name = match_criterion(raw_name)
            if matched_name:
                parsed_map[matched_name] = item

        normalized_items = []
        recomputed_total = 0
        for guide_item in marking_guide:
            criterion = guide_item.get("criterion", "")
            max_marks = int(guide_item.get("max_marks", 0))
            item = parsed_map.get(criterion, {})

            awarded_raw = item.get("awarded", 0)
            awarded = self._parse_awarded(awarded_raw, default=0)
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

    def _semantic_verify(
        self,
        question: dict,
        student_answer: str,
        retrieved_docs: list,
        current_result: dict,
    ) -> dict:
        """Run a second semantic pass to validate whether awarded marks reflect correct meaning."""
        context = self._format_context(retrieved_docs)
        current_scores = json.dumps(current_result.get("criteria_scores", []), ensure_ascii=False)

        prompt = f"""You are a semantic fact-check examiner.

Question topic: {question.get('topic', '')}
Question: {question.get('sinhala', '')}

Student answer:
{student_answer}

Retrieved context:
{context}

Current criterion scores:
{current_scores}

Task:
- Evaluate the factual meaning of the student answer for each criterion.
- Do NOT use keyword presence alone.
- Mark a criterion as incorrect or negated only if the student clearly contradicts history or gives a wrong factual meaning.
- If the answer is factually correct and relevant but not fully detailed, mark it as correct rather than uncertain.
- Use uncertain only when the meaning is genuinely unclear or the answer appears contradictory.
- If an entity is mentioned but used in a negated or wrong statement, mark it not valid.

Respond only with JSON in this exact format. The "reason" MUST be in pure Sinhala (සිංහල).
{{
  "criteria_verdicts": [
    {{
      "criterion": "exact criterion name",
      "status": "correct|incorrect|negated|uncertain|irrelevant",
      "reason": "short reason in Sinhala"
    }}
  ]
}}"""

        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0.0, "num_predict": 800},
                },
                timeout=None,  # Wait indefinitely until OLLAMA returns a response
            )
            response.raise_for_status()
            raw = response.json().get("response", "")
            parsed = self._parse_json(raw)
            if parsed.get("error"):
                return {"criteria_verdicts": []}
            return parsed
        except Exception:
            return {"criteria_verdicts": []}

    def _apply_semantic_verdict(self, result: dict, semantic_verdict: dict) -> dict:
        """Adjust scores when semantic verification indicates the meaning is incorrect/negated/uncertain."""
        verdicts = semantic_verdict.get("criteria_verdicts", [])
        if not verdicts:
            return result

        verdict_map = {
            v.get("criterion", ""): v
            for v in verdicts
            if isinstance(v, dict) and v.get("criterion")
        }

        recomputed_total = 0
        updated = []
        for item in result.get("criteria_scores", []):
            criterion = item.get("criterion", "")
            awarded = int(item.get("awarded", 0))
            verdict = verdict_map.get(criterion, {})
            status = str(verdict.get("status", "")).strip().lower()
            reason = str(verdict.get("reason", "")).strip()

            if status in {"incorrect", "negated", "irrelevant"}:
                # Deduct 1 mark instead of zeroing out completely to prevent total score loss
                awarded = max(0, awarded - 1)
                if reason:
                    item["evidence"] = (
                        f"{item.get('evidence', '').strip()} තේරුම් පරීක්ෂාව (Semantic check): {reason}".strip()
                    )
            elif status == "uncertain":
                if reason:
                    item["evidence"] = (
                        f"{item.get('evidence', '').strip()} තේරුම් පරීක්ෂාව (සඳහා): {reason}".strip()
                    )

            item["awarded"] = max(0, min(awarded, int(item.get("max", 0))))
            recomputed_total += item["awarded"]
            updated.append(item)

        result["criteria_scores"] = updated
        result["total"] = max(0, min(recomputed_total, 20))
        return result

    def _ollama_error(self, msg: str) -> dict:
        return {
            "criteria_scores": [],
            "total": 0,
            "overall_comment": f"Scoring error: {msg}",
            "strengths": "",
            "improvements": "",
            "error": msg,
        }
