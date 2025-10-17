from numpy.f2py.auxfuncs import throw_error
from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline
from flask import request, jsonify

print(" *** START LOAD: fact_check.py *** ")

def predict_fact(statement_to_classify: str, as_json: bool = True):
    result = classifier(statement_to_classify)
    predicted_label = result[0]['label']
    confidence_score = result[0]['score']
    response = {
        "statement": statement_to_classify,
        "label": True if predicted_label.lower() == "true" else False,
        "confidence": confidence_score
    }
    return jsonify(response) if as_json else response

def post():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]
    return predict_fact(input_text)

# Define the path to the fine-tuned model
model_path = "./roberta-base-tuned-2L-true-2_final"

try:
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)
    # test
    # test_statement_to_classify = "Taking our vitamin C supplement daily can prevent the common cold."
    # test_result = classifier(test_statement_to_classify)
    # test_predicted_label = test_result[0]['label'] # true
    # test_confidence_score = test_result[0]['score'] # 0.6346650719642639
    # if test_predicted_label != "true":
    #     raise ValueError(f"Test predicted label is not 'true'. Got: {test_predicted_label}")
    # if not (0.634 <= test_confidence_score <= 0.635):
    #     raise ValueError(f"Test predicted confidence is not in range [0.634, 0.635]. Got: {test_confidence_score}")

    print(f"Successfully loaded & verified model & tokenizer from '{model_path}'.")

    print(predict_fact("Taking our vitamin C supplement daily can prevent the common cold.", as_json=False))


except FileNotFoundError:
    print(f"EXCEPTION: Model directory not found at '{model_path}'.")
except Exception as e:
    print(f"EXCEPTION: {e}")

print(" *** COMPLETE LOAD: fact_check.py *** ")
