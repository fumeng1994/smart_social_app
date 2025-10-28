from dotenv import load_dotenv
import os

load_dotenv()
PROJECT_ROOT = os.getenv("PROJECT_ROOT")
if not PROJECT_ROOT:
    raise ValueError("PROJECT_ROOT not set in .env")

from flask import Flask
from flask_cors import CORS
from src import score_text

app = Flask(__name__)
CORS(app)



@app.route("/score/text", methods=["POST"])
def score_text_post():
    return score_text.post()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)