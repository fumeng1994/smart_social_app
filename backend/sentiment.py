from flask import request, jsonify
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def get_sentiment(text):
    score = analyzer.polarity_scores(text)
    return score

def get_sentiment_lexicon(text):
    score = analyzer_with_lexicon.polarity_scores(text)
    return score

def get_remark(lexicon_score):
    remark = 'None'
    if lexicon_score['compound'] > 0:
        remark = 'Neutral'
    if lexicon_score['compound'] > 0.3:
        remark = 'Mildly persuasive'
    if lexicon_score['compound'] > 0.6:
        remark = 'Strongly persuasive'
    if lexicon_score['compound'] > 0.8:
        remark = 'Forceful marketing'
    return remark

def post():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]

    lexicon_score = get_sentiment_lexicon(input_text)
    # print(lexicon_score)


    return jsonify(
    {
        "text": input_text,
        # "score": get_sentiment(input_text),
        "lexicon_score": lexicon_score,
        "remark": get_remark(lexicon_score)
    }
    ), 200



custom_health_lexicon = {
    # Positive Marketing Buzzwords
    "detox": 2.3, "cleanse": 2.2, "revitalize": 2.6, "rejuvenate": 2.6,
    "refresh": 2.2, "restore": 2.5, "recharge": 2.4, "renew": 2.5,
    "boost": 2.5, "immune boost": 2.8, "energize": 2.7, "uplift": 2.3,
    "vitality": 2.6, "balance": 2.1, "strengthen": 2.5, "optimize": 2.2,
    "maximize": 2.1, "support": 2.0, "enhance": 2.2, "empower": 2.3,

    # Natural & Organic
    "all-natural": 2.4, "organic": 2.2, "pure": 2.0, "clean": 2.1,
    "plant-based": 2.3, "herbal": 2.1, "holistic": 2.0, "vegan": 2.0,
    "non-gmo": 2.2, "chemical-free": 2.3, "additive-free": 2.2,
    "preservative-free": 2.1, "eco-friendly": 2.0, "sustainable": 2.0,

    # Breakthrough / Hype
    "miracle": 3.2, "breakthrough": 2.8, "transform": 2.7,
    "life-changing": 3.3, "amazing": 2.5, "incredible": 2.6,
    "astonishing": 2.7, "remarkable": 2.6, "unbelievable": 2.8,
    "extraordinary": 2.6, "revolutionary": 2.9, "exceptional": 2.5,
    "spectacular": 2.5, "fantastic": 2.5, "powerful": 2.3,
    "superior": 2.2, "premium": 2.2, "exclusive": 2.0, "elite": 2.1,

    # Speed / Effectiveness
    "fast-acting": 2.4, "instant": 2.3, "immediate": 2.3,
    "quick": 2.1, "rapid": 2.1, "effective": 2.4, "lasting": 2.1,
    "permanent": 2.2, "enduring": 2.2, "guaranteed": 2.5, "proven": 2.7,
    "clinically proven": 3.0, "evidence-based": 2.6,
    "backed by science": 2.8, "scientifically backed": 3.0,
    "doctor recommended": 2.9, "expert approved": 2.7,
    "trusted": 2.8, "reliable": 2.3, "quality": 2.1,
    "certified": 2.3, "lab-tested": 2.1,

    # Wellness & Feelings
    "wellness": 2.2, "healthy": 2.3, "fit": 2.2, "slim": 2.1,
    "glow": 2.4, "radiant": 2.4, "youthful": 2.3, "beautiful": 2.4,
    "strong": 2.3, "resilient": 2.4, "calm": 2.3, "relaxed": 2.2,
    "focused": 2.1, "concentration": 2.1, "clarity": 2.3,
    "mental clarity": 2.5, "stress-free": 2.6, "pain-free": 2.5,
    "energized": 2.6, "motivated": 2.3, "empowered": 2.4,
    "confidence": 2.4, "happiness": 2.5, "joyful": 2.6,

    # Urgency / Scarcity
    "limited time": 1.7, "hurry": 1.5, "act now": 2.0,
    "don’t wait": 1.8, "don’t miss out": 1.9, "exclusive offer": 1.9,
    "special deal": 1.8, "one-time": 1.7, "while supplies last": 1.8,
    "only today": 1.9, "now available": 1.7, "get yours today": 1.8,

    # Negatives (health concerns, risks)
    "fatigue": -2.4, "tired": -2.2, "exhausted": -2.5,
    "burnout": -2.4, "stress": -2.2, "anxiety": -2.5, "worry": -2.2,
    "fear": -2.4, "pain": -2.5, "ache": -2.2, "sore": -2.1,
    "weak": -2.1, "fragile": -2.3, "illness": -2.6, "disease": -2.7,
    "sickness": -2.4, "cold": -1.8, "flu": -2.1, "infection": -2.5,
    "inflammation": -2.3, "toxin": -2.0, "toxins": -2.2,
    "side effects": -2.7, "chemicals": -2.3, "synthetic": -2.0,
    "harmful": -2.8, "dangerous": -3.0, "unsafe": -2.7,
    "addiction": -2.8, "dependency": -2.6, "overdose": -3.0,

    # Neutral but Persuasive Phrasing (mildly positive)
    "new": 1.2, "improved": 1.5, "advanced": 1.7, "next generation": 1.6,
    "innovative": 1.8, "modern": 1.5, "unique": 1.6, "special": 1.5,
    "value": 1.6, "affordable": 1.7, "best-selling": 1.9,
    "popular": 1.6, "top-rated": 1.8, "customer favorite": 1.8,
    "recommended": 1.7, "endorsed": 1.6,

    # Lifestyle-Oriented Terms
    "weight loss": 2.3, "slimming": 2.2, "fat burning": 2.3,
    "metabolism": 2.2, "digestion": 2.0, "gut health": 2.1,
    "heart health": 2.3, "immune system": 2.4,
    "longevity": 2.5, "anti-aging": 2.4, "memory": 2.1,
    "focus": 2.2, "sleep": 2.1, "restful": 2.2, "deep sleep": 2.3,
    "balance hormones": 2.2, "reduce cravings": 2.1,
    "curb appetite": 2.1, "detoxify": 2.3, "clean living": 2.2
}

analyzer = SentimentIntensityAnalyzer()
analyzer_with_lexicon = SentimentIntensityAnalyzer()
analyzer_with_lexicon.lexicon.update(custom_health_lexicon)