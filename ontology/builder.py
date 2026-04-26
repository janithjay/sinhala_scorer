# ontology/builder.py
"""
Creates and saves the Anuradhapura OWL ontology using owlready2.
Run this once to generate anuradhapura.owl
"""

import os
from owlready2 import *

ONTO_PATH = os.path.join(os.path.dirname(__file__), "anuradhapura.owl")


def build_ontology():
    onto = get_ontology("http://anuradhapura.lk/onto.owl")

    with onto:
        # Classes
        class HistoricalFigure(Thing):
            pass

        class King(HistoricalFigure):
            pass

        class ReligiousFigure(HistoricalFigure):
            pass

        class Place(Thing):
            pass

        class Reservoir(Place):
            pass

        class Dagoba(Place):
            pass

        class Monastery(Place):
            pass

        class City(Place):
            pass

        class Concept(Thing):
            pass

        class Religion(Concept):
            pass

        class AdministrativeUnit(Concept):
            pass

        class Technology(Concept):
            pass

        class TimePeriod(Thing):
            pass

        # Properties
        class ruled(King >> City):
            pass

        class builtTank(King >> Reservoir):
            pass

        class builtDagoba(King >> Dagoba):
            pass

        class builtMonastery(King >> Monastery):
            pass

        class promotedReligion(HistoricalFigure >> Religion):
            pass

        class defeated(King >> HistoricalFigure):
            pass

        class locatedIn(Place >> Place):
            pass

        class partOf(AdministrativeUnit >> AdministrativeUnit):
            pass

        class usedIn(Technology >> Place):
            pass

        class associatedWith(Thing >> Thing):
            pass

        # Individuals: cities
        anuradhapura_city = City("Anuradhapura")
        anuradhapura_city.label = ["Anuradhapura", "අනුරාධපුරය"]

        # Individuals: religion
        buddhism = Religion("Buddhism")
        buddhism.label = ["Buddhism", "බෞද්ධ ආගම"]
        theravada = Religion("Theravada")
        mahayana = Religion("Mahayana")

        # Individuals: kings
        pandukabhaya = King("Pandukabhaya")
        pandukabhaya.label = ["Pandukabhaya", "පාණ්ඩුකාභය"]
        pandukabhaya.ruled = [anuradhapura_city]

        devanampiyatissa = King("Devanampiyatissa")
        devanampiyatissa.label = ["Devanampiyatissa", "දේවානම්පිය තිස්ස"]
        devanampiyatissa.promotedReligion = [buddhism]
        devanampiyatissa.ruled = [anuradhapura_city]

        dutugamunu = King("Dutugamunu")
        dutugamunu.label = ["Dutugamunu", "දුටුගැමුණු", "Gamini"]

        vasabha = King("Vasabha")
        vasabha.label = ["Vasabha", "වසභ"]

        mahasena = King("Mahasena")
        mahasena.label = ["Mahasena", "මහාසේන"]
        mahasena.promotedReligion = [mahayana]

        dhatusena = King("Dhatusena")
        dhatusena.label = ["Dhatusena", "ධාතුසේන"]

        kasyapa = King("Kasyapa")
        kasyapa.label = ["Kasyapa", "කාශ්යප", "Kassapa"]

        valagamba = King("Valagamba")
        valagamba.label = ["Valagamba", "වළගම්බා", "Vattagamani"]

        # Individuals: religious figures
        mahinda = ReligiousFigure("MahindaThero")
        mahinda.label = ["Mahinda", "මිහිඳු මහ රහතන් වහන්සේ", "Arahat Mahinda"]

        sangamitta = ReligiousFigure("SangamittaTheri")
        sangamitta.label = ["Sangamitta", "සංඝමිත්තා"]

        # Individuals: reservoirs
        nuwara_wewa = Reservoir("NuwaraWewa")
        nuwara_wewa.label = ["Nuwara Wewa", "නුවර වැව"]
        pandukabhaya.builtTank = [nuwara_wewa]

        tissa_wewa = Reservoir("TissaWewa")
        tissa_wewa.label = ["Tissa Wewa", "තිස්ස වැව"]
        devanampiyatissa.builtTank = [tissa_wewa]

        minneriya = Reservoir("MinneriyaTank")
        minneriya.label = ["Minneriya", "මිනේරිය ජලාශය", "Minneriya Wewa"]
        mahasena.builtTank = [minneriya]

        kala_wewa = Reservoir("KalaWewa")
        kala_wewa.label = ["Kala Wewa", "කලා වැව"]
        dhatusena.builtTank = [kala_wewa]

        basawakkulama = Reservoir("Basawakkulama")
        basawakkulama.label = ["Basawakkulama", "බසවක්කුලම", "Abhaya Wewa"]

        # Individuals: dagobas
        thuparama = Dagoba("Thuparama")
        thuparama.label = ["Thuparama", "තූපාරාමය"]
        devanampiyatissa.builtDagoba = [thuparama]

        ruwanwelisaya = Dagoba("Ruwanwelisaya")
        ruwanwelisaya.label = ["Ruwanwelisaya", "රුවන්වැලිසාය", "Mahathupa"]
        dutugamunu.builtDagoba = [ruwanwelisaya]

        jetavanarama = Dagoba("Jetavanarama")
        jetavanarama.label = ["Jetavanarama", "ජේතවනාරාමය"]
        mahasena.builtDagoba = [jetavanarama]

        abhayagiri_dagoba = Dagoba("AbhayagiriDagoba")
        abhayagiri_dagoba.label = ["Abhayagiri", "අභයගිරිය"]
        valagamba.builtDagoba = [abhayagiri_dagoba]

        mirisavetiya = Dagoba("Mirisavetiya")
        mirisavetiya.label = ["Mirisavetiya", "මිරිසවැටිය"]
        dutugamunu.builtDagoba = [mirisavetiya]

        # Individuals: monasteries
        mahavihara = Monastery("Mahavihara")
        mahavihara.label = ["Mahavihara", "මහාවිහාරය"]
        devanampiyatissa.builtMonastery = [mahavihara]
        mahavihara.promotedReligion = [theravada]

        abhayagiri_vihara = Monastery("AbhayagiriVihara")
        abhayagiri_vihara.label = ["Abhayagiri Vihara", "අභයගිරි විහාරය"]
        valagamba.builtMonastery = [abhayagiri_vihara]
        abhayagiri_vihara.promotedReligion = [mahayana]

        jetavana_vihara = Monastery("JetavanaVihara")
        jetavana_vihara.label = ["Jetavana Vihara", "ජේතවන විහාරය"]
        mahasena.builtMonastery = [jetavana_vihara]

        # Individuals: technology
        bisokotuwa = Technology("Bisokotuwa")
        bisokotuwa.label = ["Bisokotuwa", "බිසෝකොටුව", "valve pit"]

        yoda_ela = Technology("YodaEla")
        yoda_ela.label = ["Yoda Ela", "යෝධ ඇල", "Jaya Ganga"]
        dhatusena.associatedWith = [yoda_ela]

    onto.save(file=ONTO_PATH, format="rdfxml")
    print(f"[Ontology] Saved to {ONTO_PATH}")
    return onto


def load_ontology():
    if not os.path.exists(ONTO_PATH):
        print("[Ontology] OWL file not found. Building now...")
        return build_ontology()
    onto = get_ontology(f"file://{ONTO_PATH}").load()
    return onto


def search_entity(onto, term: str) -> list:
    """
    Search the ontology for any individual whose label contains the search term.
    Returns list of dicts with entity info.
    """
    results = []
    term_lower = term.lower().strip()
    for entity in onto.individuals():
        labels = getattr(entity, "label", [])
        label_strings = [str(l).lower() for l in labels]
        name_lower = entity.name.lower()
        if any(term_lower in l for l in label_strings) or term_lower in name_lower:
            props = {}
            for prop in entity.get_properties():
                try:
                    val = prop[entity]
                    if val:
                        props[prop.name] = [str(v) for v in val]
                except Exception:
                    pass
            results.append(
                {
                    "name": entity.name,
                    "labels": [str(l) for l in labels],
                    "type": [str(t) for t in entity.is_a],
                    "properties": props,
                }
            )
    return results


if __name__ == "__main__":
    build_ontology()
    print("Ontology built successfully.")
