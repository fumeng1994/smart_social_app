
import sys
import os

# Add the parent folder to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask
from flask_cors import CORS
from backend import cifar10, sentiment, fact_check, phrase_matching
from dotenv import load_dotenv

app = Flask(__name__)
CORS(app)  # allow Angular frontend to call API

load_dotenv()
project_root = os.getenv("PROJECT_ROOT")
if project_root is None:
    raise ValueError("PROJECT_ROOT not found in .env")

@app.route("/predict/cifar10", methods=["POST"])
def predict_cifar10():
    return cifar10.classify()

@app.route("/sentiment", methods=["POST"])
def sentiment_post():
    return sentiment.post()

@app.route("/predict/fact", methods=["POST"])
def predict_fact_post():
    return fact_check.post()

@app.route("/phrase/match", methods=["POST"])
def phrase_matching_post():
    return phrase_matching.post()

def init():
    cifar10.init()
    app.register_blueprint(cifar10.bp)

if __name__ == "__main__":
    init()
    app.run(host="0.0.0.0", port=5000, debug=True)