from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline
from flask import request, jsonify
import os

print(" *** START LOAD: fact_check.py *** ")

def predict_fact(statement_to_classify: str):
    result = classifier(statement_to_classify)
    predicted_label = result[0]['label']
    confidence_score = result[0]['score']
    response = {
        "statement": statement_to_classify,
        "label": True if predicted_label.lower() == "true" else False,
        "confidence": confidence_score
    }
    return response

def post():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]
    response = predict_fact(input_text)
    return jsonify(response)

model_path =  os.getenv("PROJECT_ROOT") + "/backend/model/roberta-base-tuned-2L-true-2_final"

try:
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)
    print(f"Successfully loaded & verified model & tokenizer from '{model_path}'.")
    print(predict_fact("Taking our vitamin C supplement daily can prevent the common cold.", as_json=False))


except FileNotFoundError:
    print(f"EXCEPTION: Model directory not found at '{model_path}'.")
except Exception as e:
    print(f"EXCEPTION: {e}")

print(" *** COMPLETE LOAD: fact_check.py *** ")
