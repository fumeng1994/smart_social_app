from dotenv import load_dotenv
import os

load_dotenv()
PROJECT_ROOT = os.getenv("PROJECT_ROOT")
if not PROJECT_ROOT:
    raise ValueError("PROJECT_ROOT not set in .env")

from flask import Flask
from flask_cors import CORS
from src import fact_check, phrase_matching, sentiment

app = Flask(__name__)
CORS(app)  # allow Angular frontend to call API

@app.route("/sentiment", methods=["POST"])
def sentiment_post():
    return sentiment.post()

@app.route("/predict/fact", methods=["POST"])
def predict_fact_post():
    return fact_check.post()

@app.route("/phrase/match", methods=["POST"])
def phrase_matching_post():
    return phrase_matching.post()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)