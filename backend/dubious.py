from transformers import pipeline

classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli", framework="pt")
text = "Clinically proven to work in just 7 days!"
labels = ["dubious", "factual", "marketing"]
print(classifier(text, labels))

import re

DUBIOUS_KEYWORDS = [
    r"\bdoctor(?:'s)?\s+recommend(?:ed|s|ation)?\b",
    r"\bclinically\s+(?:proven|tested|validated)\b",
    r"\bscientifically\s+(?:proven|tested)\b",
    r"\bdermatologist(?:s)?\s+recommend\b",
    r"\bbacked\s+by\s+science\b",
    r"\bFDA[-\s]?approved\b",
    r"\bmiracle\s+cure\b",
    r"\bguaranteed\s+results\b",
    r"\btriple[-\s]?blind\b",
    r"\bdoctor[-\s]?endorsed\b",
    r"\bclinically\s+demonstrated\b",
    r"\bproven\s+to\s+work\b",
    r"\bscientifically\s+verified\b",
    r"\bdermatologist[-\s]?tested\b",
    r"\bexpert\s+recommended\b",
    r"\bbacked\s+by\s+experts\b",
    r"\bresearch[-\s]?supported\b",
    r"\bstudies\s+show\b",
    r"\btrial[-\s]?tested\b",
    r"\bscientifically\s+supported\b",
    r"\bclinically\s+confirmed\b",
    r"\bdoctor[-\s]?approved\b",
    r"\bmedical[-\s]?expert\s+recommended\b",
    r"\bproven\s+solution\b",
    r"\bclinically\s+proven\s+results\b",
    r"\btested\s+by\s+experts\b",
    r"\bscience[-\s]?backed\b",
    r"\bdermatologist[-\s]?approved\b",
    r"\bclinically\s+validated\b",
    r"\bscientifically\s+proven\s+effective\b",
    r"\bdoctor[-\s]?recommended\s+for\b",
    r"\bproven\s+to\s+relieve\b",
    r"\bclinically\s+tested\s+to\b",
    r"\btriple[-\s]?tested\b",
    r"\bscientifically\s+demonstrated\b",
    r"\bendorsed\s+by\s+experts\b",
    r"\bproven\s+method\b",
    r"\bclinically\s+proven\s+formula\b",
    r"\bscientifically\s+backed\b",
    r"\bdoctor[-\s]?recommended\s+formula\b",
    r"\bclinically\s+tested\s+results\b",
    r"\bproven\s+effective\b",
    r"\bdoctor[-\s]?recommended\s+solution\b",
    r"\bclinically\s+proven\s+solution\b",
    r"\bscientifically\s+validated\b",
    r"\bexpert\s+approved\b",
    r"\bbacked\s+by\s+scientific\s+studies\b",
    r"\bdermatologist[-\s]?endorsed\b",
    r"\bclinically\s+tested\s+formula\b",
    r"\bscience[-\s]?proven\b",
    r"\bclinically\s+proven\s+to\s+work\b",
    r"\bguaranteed\s+to\s+work\b",
    r"\bclinically\s+proven\s+efficacy\b",
    r"\bdoctor[-\s]?recommended\s+for\s+adults\b",
    r"\bclinically\s+shown\b",
    r"\bproven\s+results\b",
    r"\bclinically\s+proven\s+benefits\b",
    r"\bscientifically\s+proven\s+results\b",
    r"\bdoctor[-\s]?approved\s+formula\b",
    r"\bclinically\s+proven\s+to\s+reduce\b",
    r"\btriple[-\s]?clinically\s+tested\b",
    r"\bdermatologist\s+recommended\b",
    r"\bclinically\s+tested\s+product\b",
    r"\bscientifically\s+tested\s+product\b",
    r"\bdoctor[-\s]?recommended\s+treatment\b",
    r"\bclinically\s+proven\s+product\b",
    r"\bscientifically\s+proven\s+to\b",
    r"\bclinically\s+proven\s+formula\b",
    r"\bdoctor[-\s]?endorsed\s+product\b",
    r"\bproven\s+therapy\b",
    r"\bclinically\s+demonstrated\s+benefit\b",
    r"\bbacked\s+by\s+clinical\s+studies\b",
    r"\bclinically\s+proven\s+therapy\b",
    r"\bdoctor[-\s]?recommended\s+medicine\b",
    r"\bscientifically\s+tested\s+to\b",
    r"\bclinically\s+proven\s+to\s+help\b",
    r"\bclinically\s+proven\s+to\s+improve\b",
    r"\bdoctor[-\s]?recommended\s+pill\b",
    r"\bclinically\s+tested\s+solution\b",
    r"\bscientifically\s+proven\s+formula\b",
    r"\bguaranteed\s+health\s+benefits\b",
    r"\bclinically\s+proven\s+weight\s+loss\b",
    r"\bscientifically\s+proven\s+weight\s+loss\b",
    r"\bdoctor[-\s]?recommended\s+diet\b",
    r"\bclinically\s+tested\s+diet\b",
    r"\bproven\s+to\s+increase\b",
    r"\bclinically\s+proven\s+to\s+reduce\b",
    r"\bscientifically\s+proven\s+to\s+reduce\b",
    r"\bdoctor[-\s]?recommended\s+for\s+weight\b",
    r"\bclinically\s+proven\s+for\s+weight\b",
    r"\bmiracle\s+solution\b",
    r"\bclinically\s+proven\s+skin\b",
    r"\bscientifically\s+proven\s+skin\b",
    r"\bdoctor[-\s]?approved\s+skin\b",
    r"\bguaranteed\s+weight\s+loss\b",
    r"\bclinically\s+proven\s+pain\b",
    r"\bscientifically\s+proven\s+pain\b",
    r"\bdoctor[-\s]?recommended\s+pain\b",
    r"\bclinically\s+proven\s+supplement\b",
    r"\bscientifically\s+proven\s+supplement\b",
    r"\bdoctor[-\s]?recommended\s+supplement\b",
    r"\bproven\s+to\s+boost\b",
    r"\bclinically\s+proven\s+energy\b",
    r"\bscientifically\s+proven\s+energy\b",
    r"\bdoctor[-\s]?recommended\s+energy\b",
    r"\bclinically\s+tested\s+to\s+work\b",
    r"\bscientifically\s+tested\s+to\s+work\b",
    r"\bdoctor[-\s]?endorsed\s+treatment\b",
    r"\bmiracle\s+remedy\b",
    r"\bguaranteed\s+performance\b",
]

def keyword_flag(text: str):
    text_lower = text.lower()
    for pattern in DUBIOUS_KEYWORDS:
        if re.search(pattern, text_lower):
            return True, pattern
    return False, None

def analyze_text(text: str):
    # First, check keywords
    flagged, phrase = keyword_flag(text)
    if flagged:
        return {
            "label": "dubious",
            "score": 1.0,
            "reason": f"keyword match: {phrase}"
        }

    # If no keyword match → use zero-shot classification
    result = classifier(text, labels)
    # Highest scoring label
    best_label = result["labels"][0]
    best_score = result["scores"][0]

    return {
        "label": best_label,
        "score": float(best_score),
        "reason": "zero-shot model"
    }




examples = [
    "Doctor recommended weight loss pill!",
    "Our cream contains vitamin C and hyaluronic acid.",
    "Clinically proven to reduce fine lines in just 7 days!",
    "This was tested in a double-blind placebo-controlled RCT (Smith 2020)."
]

for text in examples:
    print(text)
    print(analyze_text(text))
    print()