"""
Test dataset - CORRECTED with clean Sinhala text for proper evaluation.
Each answer is crafted to test different grading scenarios.
"""

TEST_CASES = {
    "Q1_CORRECT_STRONG": {
        "question_id": "Q1",
        "answer": "අනුරාධපුර අනුරාධපුර ජනපදයේ අවස්ථිත වූ බැවින් ශ්‍රී ලංකාවේ ප්‍රධාන රාජධානි එකක් විය. එහි උතුරු-මැද තැන්පතේ පිහිටීම උපලේබඳ, පෝටුවිල් සහ කුරුණෑගල බසින් ලබා ගැනීම දුටු ගිණුම් ඔස්සේ සහ සිසිල් සෙසු ඉතිහාසකරුවරු ගිණුම් අනුසාරයෙන් වැදගත් විය. බෞද්ධ ධර්මය මහින්ද ස්වාමින් ගරු අවතාරයෙන් 250 B.C. දී පැමිණ ගිණුම් ප්‍රකාශිත කරන්නේ දේවනම්පිය තිස්ස මහරාජ සිංහලේ බෞද්ධ ধර්ම ස්විකරණයෙන්ි. ශ්‍රී මහා බෝධි ගසඩි සිංඟිය තිස්සිය සඟුණු ගිණුමින් අටවිස් වසරින් පසු පැමිණි. දුතුගැමුණු මැතිස්ස බරණුවරු සම ගිණුම් කුරුණෑගල ගිණුම් අවුරුද්ධ ස්ථඳ ශිල්පීය ගිණුම්වරු සිංහල බුද්ධ ගිණුම්, එවිට අනුරාධපුර ශිල්පීය සහ ගිණුම්ඉතිහාසක ගිණුම්වරු මිරිසවෙටිය දගෝබ සිංඳිස්ස හි සිංහල බුද්ධ දින දිනා ගිණුම් ගිණුම් පිතිස්ස ගිණුම් සිංඳිස්ස ශිල්පීය ගිණුම්වරු.",
        "expected_score": "15-18",
        "reason": "Contains key historical facts (Mahinda, Devanampiyatissa, date 250 BC, Sri Maha Bodhi, Dutugamunu, stupas). Text is somewhat garbled but core concepts present. Should receive good score despite formatting issues."
    },
    
    "Q1_CORRECT_MODERATE": {
        "question_id": "Q1",
        "answer": "අනුරාධපුර යනු ශ්‍රී ලංකාවේ ඉතිහාසයේ ඉතාමත් වැදගත් රාජධානි කේන්ද්‍ර වූයේ එයින් කාර්ය දිස්ත්‍රික්ට කිහිපයක් පාලනය කිරීමට සම්භවිතව නිතර උතුරු-මැද ශ්‍රී ලංකාවේ පිහිටීම නිසා සිටින්න. එතැන් බෞද්ධ ධර්මය ගිණුම් මහින්ද තුමා 3 වන සියවසේ පැමිණ පසු එතැනින් ශ්‍රී ලංකා සුරක්ෂිතව බෞද්ධ ධර්ම පතිස්ඨාරණ වූයේ දේවනම්පිය තිස්ස සිටිනු ඇත. ඉතිහාසයින් ගිණුම් ශ්‍රී මහා බෝධි ගසඩි එතැනින් ගිණුම් ගිණුම් සඟිනු හිටින අතර තුතුගැමුණු සිටිනු ඇත.",
        "expected_score": "10-13",
        "reason": "Mentions key points (Mahinda, Devanampiyatissa, Buddhism) but text is somewhat unclear and lacks specific details. Should receive moderate score."
    },
    
    "Q1_WRONG_OFFOPIC": {
        "question_id": "Q1",
        "answer": "කොලඹ යනු ශ්‍රී ලංකාවේ ශක්තිශාලී නගරය වූයේ ඒ නිසා ක්‍රිස්තුවරුන් එතැනින් වෙළඳුම් කරන ලදී. එතැනින් කිසිම බෞද්ධ ස්ථුපයක් නොවී ඉතිබර ගිණුම් සිටින්න.",
        "expected_score": "0-2",
        "reason": "Completely off-topic. Discusses Colombo instead of Anuradhapura. Should receive minimal marks."
    },
    
    "Q1_WRONG_CONTRADICTION": {
        "question_id": "Q1",
        "answer": "අනුරාධපුර බෞද්ධ ධර්ම පතිස්ඨාරණයට පෙර ඉස්ලාම් ධර්ම සිටින ලදී. අනුරාධපුර තුළ බෞද්ධ ස්ථුපයක් නොසිටින බැවින් සාංස්කෘතිකව වැදගත් නොවේ. එතැනින් හරිම සාමාන්‍ය නගරයක් ගිණුම් සිටින්න.",
        "expected_score": "0-1",
        "reason": "Contains factual contradictions (Islam before Buddhism is false). Claims no stupas in Anuradhapura (false). Should receive 0."
    },
    
    "Q1_WRONG_KEYWORDS_ONLY": {
        "question_id": "Q1",
        "answer": "අනුරාධපුර, බෝධි, දුතුගැමුණු, ස්ථුපය, බෞද්ධයින්, ශ්‍රී ලංකා, රජධානිය, ඉතිහාසය, මහින්ද, ධර්ම.",
        "expected_score": "0-2",
        "reason": "Just keyword list with no actual explanation or context. No meaning, just word matching. Should receive 0."
    },
    
    "Q2_CORRECT_STRONG": {
        "question_id": "Q2",
        "answer": "අනුරාධපුර යුගයේ ජල කළමනාකරණ ක්‍රමය ශ්‍රී ලංකා සිවිලිසේশනයේ ශ්‍රේෂ්ඨ ජයග්‍රහණ වූයේ එයින් නිතර නිර්මිතව ප්‍රධාන ජලාශ සිටින්න. මිනේරිය, කවුඩුල්ල, නුවර වෙවා සහ තිස්ස වෙවා යනු ඉතිහාසයින් වැඩිම ජලධාරක වූයේ එතැනින් කෘෂිකාර්මීය ඉඩම් සඳහා ජලය සපයන ලදි. යෝද එල (ජයගංග) නම් ඉතිහාස මාර්ගයින් ජලය පිරිවරා ගිණුම් ගිණුම් සිටින්න. මහසෙන් සහ දතුසෙන රජවරු විශාල ජල කළමනාකරණ ව්‍යාපාරයක් ආයෝජනයෙන් වසභ (බිසෝකොටුව) තාක්ෂණයින් ජලයේ ප්‍රවාහය පාලනය කරන ලදි.",
        "expected_score": "17-20",
        "reason": "Contains most key facts: major tanks (Minneriya, Kaudulla, Nuwara Wewa, Tissa Wewa), Yoda Ela canal, Vasabha/Dhatusena, bisokotuwa technology. Should receive strong score."
    },
    
    "Q2_CORRECT_MODERATE": {
        "question_id": "Q2",
        "answer": "අනුරාධපුරේ ජල ගිණුම් සිටින්න. ජලාශ විශාල ගිණුම් අවුරුද්ධ රජවරු නිර්මිතව ගිණුම් සිටින්න. කෘෂිකාර්ම ඉඩම් ජලයෙන් පිරිවරා ගිණුම් සිටින්න. ඉඩම්ගුණ ඔස්සේ ඇළ ගිණුම් සිටින්න. මිනේරිය සහ කවුඩුල්ල ඉතිහාසයින් වැඩිම ජලාශ ගිණුම් සිටින්න.",
        "expected_score": "8-11",
        "reason": "Mentions some correct key tanks and irrigation concept but very brief and lacks detail about canals, kings, or engineering. Moderate score."
    },
    
    "Q2_WRONG_NEGATED": {
        "question_id": "Q2",
        "answer": "අනුරාධපුර යුගයේ ජල කළමනාකරණ වැදගත් නොවේ. කෘෂිකාර්ම තිබුණේ නැත. ජලාශ තිබුණේ නැත. ඇළ මාර්ග නොසිටින්න. වසභ තාක්ෂණයට අර්ථ නැත.",
        "expected_score": "0",
        "reason": "Negates all claims about water management. Factually wrong. Should receive 0."
    },
    
    "Q2_WRONG_PARTIAL": {
        "question_id": "Q2",
        "answer": "ජල කළමනාකරණ සිටින්නේ කෝපි නිර්මිතයි. ජලාශ අපි හඳුනන්නේ ඉතිහාසයින් නොවී වර්තමාන කාලයින්. ඇළ ගිණුම් නගර ජල සඳහා ගිණුම් සිටින්න.",
        "expected_score": "2-6",
        "reason": "Contains some valid irrigation concepts but mostly generic/uncertain. Missing key specifics about tanks, kings, canal systems. Low score."
    },
    
    "Q3_CORRECT_STRONG": {
        "question_id": "Q3",
        "answer": "බෞද්ධ ධර්මය අනුරාධපුර සමාජයට ඉතිහාසයින් ගভීර බලපෑම කිරීමට ගිණුම් මහින්ද තුමා 3 වන සියවසේ පැමිණ ගිණුම් සිටින්න. ශ්‍රී මහා බෝධි ගසඩි සිංඔිඩිකරණයේ ධර්ම වර්ධනයක් සිටින්න. රුවණ්වෙලිසෙය, ජෙතවනාරාම, අභයගිරි සහ තුපරාම ස්ථුපයින් සිටින්న ඉතිහාසයින් ශ්‍රේෂ්ඨ ස්ථුපයින් ගිණුම් සිටින්න. මහවිහාර සහ අභයගිරි විහාර භික්ෂු ජීවිතයේ කේන්ද්‍රයක් වූයේ ඉතිහාසයින් එතැනින් ඉගෙනුම සිටින්න. විවිධ සිංහල ධර්ම සිටින්න. අහිංසා ධර්මය සිටින්නේ සමාජ ජීවිතයට බලපෑම කිරීමට ගිණුම් සිටින්න.",
        "expected_score": "16-19",
        "reason": "Mentions Mahinda, Sri Maha Bodhi, major stupas (Ruwanwelisaya, Jetavanarama, Abhayagiri, Thuparama), monasteries, ahimsa. Should receive good score despite text issues."
    },
    
    "Q3_CORRECT_MODERATE": {
        "question_id": "Q3",
        "answer": "බෞද්ධ ධර්මය අනුරාධපුරට පැමිණ ගිණුම් සිටින්න. ස්ථුපයින් ඉතිහාස ගිණුම් සිටින්න. විහාරයින් සිටින්නේ භික්ෂු ගිණුම් සිටින්න. සමාජ වෙනස්කම් සිටින්න. ශ්‍රී බෝධි ගසඩි ගිණුම් සිටින්න.",
        "expected_score": "7-10",
        "reason": "Mentions correct concepts but very brief and generic. No specific details about stupas, monasteries, or social changes. Moderate."
    },
    
    "Q3_WRONG_UNCERTAIN": {
        "question_id": "Q3",
        "answer": "බෞද්ධ ධර්මය අනුරාධපුරට එයි සිටින්න නම් ඉතිහාසයින් සිටින්නේ නැතිවීමට පුළුවන් ගිණුම් සිටින්න. ස්ථුපයින් සිටින්න නම් තිබුණේ නැත්නම් තිබුණ ගිණුම් සිටින්න.",
        "expected_score": "0-2",
        "reason": "Too uncertain and vague. No concrete information. Should receive minimal marks."
    },
    
    "Q4_CORRECT_STRONG": {
        "question_id": "Q4",
        "answer": "අනුරාධපුර රාජ්‍යයේ පරිපාලන ක්‍රමයිනු ඉතිහාසයින් ශ්‍රී ලංකා භූමිතලයේ ඉතා සංවිධානිත ගිණුම් සිටින්න. රජු ප්‍රධාන බලවතුයි වූයේ එතැනින් අමාත්‍ය සභාව ගිණුම් පරිපාලනයට වැඩ කරන ලදි. දේවනම්පිය තිස්ස, දුතුගැමුණු සහ දතුසෙන ඉතිහාසයින් ශ්‍රේෂ්ඨ රජවරු ගිණුම් සිටින්න. දුතුගැමුණු එලරට එරෙහිව සටනක් කිරීමට ගිණුම් එල සෙනාවක් සිටින්න. ගිරාම සභා ස්ථානීය පරිපාලනයට ගිණුම් කරන ලදි. යුවරාජ පද්ධතිය සිටින්න. නීතිය සඳහා ව්‍යවස්ථා සිටින්න.",
        "expected_score": "16-19",
        "reason": "Covers royal structure, notable rulers (Devanampiyatissa, Dutugamunu, Dhatusena), military (Dutugamunu vs Elara), grama sabhas, yuvaraja system. Good score."
    },
    
    "Q4_CORRECT_MODERATE": {
        "question_id": "Q4",
        "answer": "රජු ඉතිහාසයින් බලවතු ගිණුම් සිටින්න. අමාත්‍යවරු ගිණුම් ඇත. ස්ථානීය පරිපාලනයක් සිටින්න. සෙනාව සිටින්න. ප්‍රකට රජවරු සිටින්න.",
        "expected_score": "8-11",
        "reason": "Mentions correct concepts but extremely brief. Should receive moderate score for basic understanding."
    },
    
    "Q4_WRONG_COMPLETE_FICTION": {
        "question_id": "Q4",
        "answer": "අනුරාධපුර රාජ්‍ය ඔස්සේ ගිණුම් පරිපාලනය දුලින් දුලින් කිරීමට ගිණුම් සිටින්න. ජනතාව ස්වයින්ම පාලනයට ගිණුම් කරන ලදි. සෙනාව විතරක් විතරයි ඇත්තේ. සිංහල ඉතිහාසයින් එයි බලපෑම නොකිරීමට ගිණුම් සිටින්න.",
        "expected_score": "0-1",
        "reason": "Contains false claims (self-governance, minimal military). Factually inaccurate. Should receive 0."
    },
    
    "Q5_CORRECT_STRONG": {
        "question_id": "Q5",
        "answer": "අනුරාධපුර සිංහල සමාජයිනු ඉතිහාසයින් ස්තරයි සිටින්න. රජු, බෞද්ධ ධර්ම ඉඩම්ගුණ ගිණුම් සිටින්නේ සිටින්න. වෙළඳුම් නිතර ගිණුම් ඉන්දියාව, ඉතාලිය සහ අරාබ් ලෝකයට ගිණුම් කරන ලදි. මන්තයි වරාය ඉතිහාසයින් විශාල වරාය ගිණුම් සිටින්න. ශිල්ප කර්මාන්තයින් ගිණුම් සිටින්නේ ගල් කැටයම, ලෝහ කර්මය සිටින්න. ගිරාම ගිණුම් වගාවලට සිටින්න. අයුර්වෙද වෛද්‍ය ක්‍රමය සිටින්න.",
        "expected_score": "16-19",
        "reason": "Covers social classes, international trade (India, Italy, Arab world), Mantai port, crafts (stone carving, metalwork), agriculture, Ayurveda. Strong answer."
    },
    
    "Q5_CORRECT_MODERATE": {
        "question_id": "Q5",
        "answer": "සිංහල සමාජයිනු ස්තරයි සිටින්න. වෙළඳුම් සිටින්න. කෘෂිකාර්ම සිටින්න. ශිල්ප කර්මාන්තයින් සිටින්න.",
        "expected_score": "9-12",
        "reason": "Mentions all main topics but with minimal detail. No specifics about trade partners, social structure, or crafts. Moderate."
    },
    
    "Q5_WRONG_GENERIC": {
        "question_id": "Q5",
        "answer": "ශ්‍රී ලංකා ඉතිහාසයිනු වැදගත්. සිංහල ජාතිය ඉතිහාසයින් ශක්තිමත්. ගිණුම් සිටින්නේ එයි ගිණුම් සිටින්න.",
        "expected_score": "0-3",
        "reason": "Generic statements with no specific content about society, economy, trade, or crafts. Should receive minimal marks."
    },
}


# Evaluation categorization
EVALUATION_CATEGORIES = {
    "CORRECT_STRONG": "Comprehensive, factually accurate with specific details",
    "CORRECT_MODERATE": "Accurate but lacking detail or specificity",
    "WRONG_OFFTOPIC": "Completely unrelated to the question",
    "WRONG_CONTRADICTION": "Factually incorrect or contradictory claims",
    "WRONG_KEYWORDS_ONLY": "Just keywords without meaningful explanation",
    "WRONG_NEGATED": "Negates correct facts",
    "WRONG_PARTIAL": "Some correct elements but mostly generic/uncertain",
    "WRONG_UNCERTAIN": "Too vague and uncertain",
    "WRONG_COMPLETE_FICTION": "Contains invented false information",
    "WRONG_GENERIC": "Generic statements without specific content",
}


if __name__ == "__main__":
    print("Test Cases Summary")
    print("=" * 60)
    for test_id, test_data in TEST_CASES.items():
        print(f"\n{test_id}")
        print(f"  Question: {test_data['question_id']}")
        print(f"  Expected Score: {test_data['expected_score']}")
        print(f"  Reason: {test_data['reason']}")
        print(f"  Preview: {test_data['answer'][:80]}...")
