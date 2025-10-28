from flask import request, jsonify, abort
from backend.src.fact_check import predict_fact
from backend.src.phrase_matching import find_similar_phrases_in_text_and_json
from backend.src.sentiment import get_sentiment_lexicon


def post():

    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]

    fact_check =  predict_fact(input_text)
    sentiment_score = get_sentiment_lexicon(input_text)
    phrase_matching = find_similar_phrases_in_text_and_json(input_text, legitimacy=True)

    print("fact_check:", fact_check["confidence"])
    print("sentiment_score:", 1 - sentiment_score["compound"])
    print("phrase_matching:", phrase_matching["trust_score"])

    total_score = 0.6 * fact_check["confidence"] + 0.2 * (1 - sentiment_score["compound"]) + 0.2 * phrase_matching["trust_score"]
    print("totalScore:", total_score)
    zzz = fact_check.confidence

    return jsonify(
        {
            "text": input_text,
            "fact_check": fact_check,
            "sentiment_score": sentiment_score,
            "phrase_matching": phrase_matching,
            "total_score": total_score
        }
    ), 200