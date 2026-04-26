# agents/ontology_agent.py
import re

from ontology.builder import load_ontology, search_entity

_onto = None
_ontology_terms = None


def get_onto():
    global _onto
    if _onto is None:
        _onto = load_ontology()
    return _onto


class OntologyAgent:
    """
    Checks the student's answer against the OWL ontology.
    Identifies named entities (kings, dagobas, reservoirs, etc.)
    and verifies their relationships.
    """

    CANDIDATE_TERMS = [
        "Anuradhapura",
        "Devanampiyatissa",
        "Dutugamunu",
        "Mahasena",
        "Dhatusena",
        "Vasabha",
        "Valagamba",
        "Kasyapa",
        "Pandukabhaya",
        "Mahinda",
        "Sangamitta",
        "Buddhism",
        "Theravada",
        "Mahayana",
        "Ruwanwelisaya",
        "Thuparama",
        "Jetavanarama",
        "Abhayagiri",
        "Mirisavetiya",
        "Mahavihara",
        "Minneriya",
        "NuwaraWewa",
        "TissaWewa",
        "KalaWewa",
        "Basawakkulama",
        "YodaEla",
        "Bisokotuwa",
        "දේවානම්පිය",
        "දුටුගැමුණු",
        "මහාසේන",
        "ධාතුසේන",
        "මිනේරිය",
        "රුවන්වැලිසාය",
        "ජේතවනාරාමය",
        "අභයගිරිය",
        "මහාවිහාරය",
        "යෝධ ඇල",
        "බිසෝකොටුව",
        "කලා වැව",
        "මිහිඳු",
    ]

    ALIAS_MAP = {
        "දේවානම්පිය තිස්ස": "Devanampiyatissa",
        "දුටුගැමුණු රජු": "Dutugamunu",
        "වළගම්බා": "Valagamba",
        "යෝධ ඇල": "YodaEla",
        "ජය ගංගා": "YodaEla",
        "බිසෝ කොටුව": "Bisokotuwa",
        "බිසෝකොටුව": "Bisokotuwa",
        "රුවන්වැලි සෑය": "Ruwanwelisaya",
        "අනුරාධපුරය": "Anuradhapura",
        "මහින්ද හිමි": "Mahinda",
        "සංඝමිත්තා": "Sangamitta",
        "කලා වැව": "KalaWewa",
        "තිස්ස වැව": "TissaWewa",
        "නුවර වැව": "NuwaraWewa",
    }

    def run(self, student_answer: str) -> dict:
        """
        Scans student answer for known entities and returns
        ontology verification results.
        """
        onto = get_onto()
        found_entities = []
        answer_lower = student_answer.lower()
        answer_normalized = self._normalize_text(student_answer)

        candidate_terms = set(self.CANDIDATE_TERMS)
        candidate_terms.update(self._collect_ontology_terms(onto))

        for alias, canonical in self.ALIAS_MAP.items():
            if self._normalize_text(alias) in answer_normalized:
                candidate_terms.add(canonical)
                candidate_terms.add(alias)

        for term in candidate_terms:
            term_normalized = self._normalize_text(term)
            if not term_normalized:
                continue
            if term.lower() in answer_lower or term_normalized in answer_normalized:
                matches = search_entity(onto, term)
                for match in matches:
                    if not any(e["name"] == match["name"] for e in found_entities):
                        found_entities.append(match)

        result = {
            "entities_found": found_entities,
            "entity_count": len(found_entities),
            "entity_names": [e["name"] for e in found_entities],
            "summary": self._summarize(found_entities),
        }

        print(f"[OntologyAgent] Found {len(found_entities)} ontology entities.")
        return result

    def _summarize(self, entities: list) -> str:
        if not entities:
            return "No recognized historical entities found in the answer."
        names = [e["name"] for e in entities]
        return f"Recognized {len(names)} historical concepts: {', '.join(names)}."

    def _collect_ontology_terms(self, onto) -> list:
        """Collect entity names and labels from ontology to improve recall."""
        global _ontology_terms
        if _ontology_terms is not None:
            return _ontology_terms

        terms = set()
        for entity in onto.individuals():
            terms.add(str(entity.name))
            labels = getattr(entity, "label", [])
            for label in labels:
                terms.add(str(label))

        _ontology_terms = sorted(t for t in terms if t and t.strip())
        return _ontology_terms

    def _normalize_text(self, text: str) -> str:
        """Lowercase and remove separators to match Sinhala/English variants."""
        normalized = (text or "").lower().strip()
        normalized = re.sub(r"[\s_\-.,;:!?()\[\]{}'\"`]+", "", normalized)
        return normalized
