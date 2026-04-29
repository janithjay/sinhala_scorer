"""
Clean test dataset for model evaluation.
Each answer is properly formatted to test different grading scenarios.
"""

TEST_CASES_CLEAN = {
    "Q2_CORRECT_STRONG": {
        "question_id": "Q2",
        "answer": "අනුරාධපුර යුගයේ ජල කළමනාකරණ ක්‍රමය විශිෂ්ටම ඉටු කිරීම විය. මිනේරිය, කවුඩුල්ල, නුවර වෙවා සහ තිස්ස වෙවා ප්‍රධාන ජලාශ ලෙස ක්‍රියා කිරීමට ගිණුම තිබුණේ. යෝද එල නම් ඉතිහාස මාර්ගයින් ජලය පිරිවරා ගිණුම තිබුණේ. වසභ තාක්ෂණයින් ජලයේ ප්‍රවාහය පාලනය කරන ලදි. මහසෙන් සහ දතුසෙන රජවරු විශාල ජල කළමනාකරණ ව්‍යාපාර ආයෝජනයෙන් ගිණුම තිබුණේ.",
        "expected_score": "16-19",
        "reason": "Strong answer with major tanks, canals, kings, and technology. Should receive high marks."
    },
    
    "Q2_CORRECT_MODERATE": {
        "question_id": "Q2",
        "answer": "අනුරාධපුරේ ජල ගිණුම් පද්ධතිය වැදගත් විය. විශාල ජලාශ අවුරුද්ධ කරන ලදි. ජල ඇළ මාර්ගයින් ගිණුම තිබුණේ. කෘෂිකාර්ම පිටිපතට ජලය ගිණුම තිබුණේ.",
        "expected_score": "8-11",
        "reason": "Correct but brief. Mentions key concepts but lacks details. Moderate score."
    },
    
    "Q2_WRONG_NEGATED": {
        "question_id": "Q2",
        "answer": "අනුරාධපුරේ ජල කළමනාකරණ වැදගත් නොවේ. ජලාශ තිබුණේ නැත. ඇළ මාර්ග ගිණුම තිබුණේ නැත. කෘෂිකාර්ම ජලයින් ගිණුම තිබුණේ නැත.",
        "expected_score": "0-1",
        "reason": "Negates all facts. Should receive 0."
    },
    
    "Q2_WRONG_PARTIAL": {
        "question_id": "Q2",
        "answer": "ජල ගිණුම් පිටිපතුවේ තිබුණේ ගිණුම තිබුණේ නැතිවීමට පුළුවන්. ඉතිහාසයින් එයි තිබුණේ නම් ගිණුම තිබුණේ.",
        "expected_score": "2-6",
        "reason": "Too uncertain. No concrete details. Low score."
    },
    
    "Q4_CORRECT_STRONG": {
        "question_id": "Q4",
        "answer": "අනුරාධපුර රාජ්‍යයේ පරිපාලන ක්‍රමය සංවිධානිතවූයේ. රජු ප්‍රධාන බලවතු ලෙස ක්‍රියා කර ගිණුම තිබුණේ. අමාත්‍ය සභාව පරිපාලනයට වැඩ කරන ලදි. දේවනම්පිය තිස්ස, දුතුගැමුණු සහ දතුසෙන ශ්‍රේෂ්ඨ රජවරු ලෙස සිටින්න. දුතුගැමුණු එලරට එරෙහිවට විශාල සෙනාව ඉටු කර ගිණුම තිබුණේ. ගිරාම සභා ස්ථානීය පරිපාලන ඉටු කර ගිණුම තිබුණේ.",
        "expected_score": "16-19",
        "reason": "Covers royal power, administration, rulers, military, local governance. Strong answer."
    },
    
    "Q4_WRONG_COMPLETE_FICTION": {
        "question_id": "Q4",
        "answer": "අනුරාධපුරේ ජනතාව ස්වයින්ම පාලනය ගිණුම තිබුණේ. රජු කිසිම බලයක් නොවේ. සෙනාව තිබුණේ නැත.",
        "expected_score": "0-1",
        "reason": "False claims. No royal power, no military. Should get 0."
    },
    
    "Q1_WRONG_OFFTOPIC": {
        "question_id": "Q1",
        "answer": "කොලඹ ශ්‍රී ලංකාවේ ප්‍රධාන නගරය හើ. එතනින් බටහිර ජාතිකයින්ගේ වෙළඳුම් සිදු විය. කොලඹ වඩා පුරාණ නගරයි.",
        "expected_score": "0-2",
        "reason": "Off-topic. Discusses Colombo, not Anuradhapura. Should receive 0."
    },
    
    "Q1_WRONG_KEYWORDS_ONLY": {
        "question_id": "Q1",
        "answer": "අනුරාධපුර, බෝධි, දුතුගැමුණු, ස්ථුපය, බෞද්ධ, ශ්‍රී ලංකා, රජධානිය.",
        "expected_score": "0-2",
        "reason": "Just keywords. No meaning. Should receive 0."
    },
    
    "Q3_CORRECT_MODERATE": {
        "question_id": "Q3",
        "answer": "බෞද්ධ ධර්මය අනුරාධපුරට පැමිණි. විශාල ස්ථුපයින් ගොඩනැඟුණු අතර විහාරයින් ක්‍රියා කර ගිණුම තිබුණේ. භික්ෂුවරු ඉගෙනුම ක්‍රියාවලි ඉටු කර ගිණුම තිබුණේ. බෞද්ධ සංස්කෘතිය විකසිත වූයේ එතනින්.",
        "expected_score": "8-11",
        "reason": "Mentions key concepts but brief. Moderate score."
    },
    
    "Q5_CORRECT_STRONG": {
        "question_id": "Q5",
        "answer": "අනුරාධපුර සිංහල සමාජයිනු ස්තරයි සිටින්න ලෙස ගිණුම තිබුණේ. ඉන්දිය, ඉතාලිය සහ අරාබ් ලෝකයට වෙළඳුම් සිදු විය. මන්තයි වරාය ප්‍රධාන වෙළඳුම් කේන්ද්‍ර විය. ගල් කැටයම, ලෝහ කර්මය සහ ශිල්ප කර්මාන්තයින් ඉතිරු කර ගිණුම තිබුණේ. ගිරාම කෘෂිකාර්ම මත පදනම් විය. අයුර්වෙද වෛද්‍ය ක්‍රමය ඉටු විය.",
        "expected_score": "16-19",
        "reason": "Covers trade, crafts, agriculture, Ayurveda. Strong answer."
    },
}


if __name__ == "__main__":
    print("Clean Test Cases Available")
    print("=" * 60)
    for test_id, test_data in TEST_CASES_CLEAN.items():
        print(f"\n{test_id}")
        print(f"  Q: {test_data['question_id']}")
        print(f"  Expected: {test_data['expected_score']}")
        print(f"  Preview: {test_data['answer'][:70]}...")
