from flask import request, jsonify, abort
from backend.src.fact_check import predict_fact
from backend.src.phrase_matching import find_similar_phrases_in_text_and_json
from backend.src.sentiment import get_sentiment_lexicon
from backend.src.google_vision import detect_text

def score(input_text):
    fact_check = predict_fact(input_text)
    sentiment_score = get_sentiment_lexicon(input_text)
    phrase_matching = find_similar_phrases_in_text_and_json(input_text, legitimacy=True)

    print("fact_check:", fact_check["confidence"])
    print("sentiment_score:", 1 - sentiment_score["compound"])
    print("phrase_matching:", phrase_matching["trust_score"])

    total_score = 0.6 * fact_check["confidence"] + 0.2 * (1 - sentiment_score["compound"]) + 0.2 * phrase_matching["trust_score"]
    print("totalScore:", total_score)

    return jsonify(
        {
            "text": input_text,
            "fact_check": fact_check,
            "sentiment_score": sentiment_score,
            "phrase_matching": phrase_matching,
            "total_score": total_score
        }
    ), 200


def post_image():
    if 'image' not in request.files:
        return jsonify({"error": "No 'image' file part in request"}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        image_bytes = file.read()
        extracted_text = detect_text(image_bytes)
        return score(extracted_text)
    except Exception as e:
        print(f"An error occurred: {e}")
        return jsonify({"error": str(e)}), 500


def post_text():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]
    return score(input_text)
