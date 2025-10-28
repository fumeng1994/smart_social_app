import re
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from flask import request, jsonify
import json
import os

print(" *** START LOAD: phrase_matching.py *** ")

window_sizes = [2, 3, 4, 5]
threshold = 0.50
print("Loading sentence-transformer model...")

local_model_path = os.getenv("PROJECT_ROOT") + "/backend/model/all-mpnet-base-v2"
MODEL = SentenceTransformer(local_model_path)

print("Model loaded.")

KNOWN_DUBIOUS_TERMS = [
    # Appeals to Authority & Science
    'Doctor Recommended',
    'Clinically Proven',
    'Scientifically Proven',
    'Clinically Tested',
    'Research Backed',
    'Evidence-Based',
    'Expert-Approved',
    'FDA Registered',
    'FDA Compliant',

    # Exaggerated & Unprovable Claims
    'Miracle Cure',
    'Magic Bullet',
    'Revolutionary',
    'Breakthrough',
    'Secret Formula',
    'Ancient Secret',
    'Guaranteed Results',
    'Risk-Free',
    'Unlocks Your Potential',
    'State-of-the-Art',
    'Cutting-Edge',

    # "Natural" & Purity Fallacies
    'All Natural',
    '100% Natural',
    'Chemical-Free',
    'Detox',
    'Cleanse',
    'Pure',
    'Wholesome',
    'No Added'
]

# Pre-encode the known terms (as you already do, which is good)
DUBIOUS_EMBEDDINGS = MODEL.encode(KNOWN_DUBIOUS_TERMS)


def find_similar_phrases_in_text(text, legitimacy=True, debug=False):
    """
    Finds phrases in a text semantically similar to a known list using
    a sliding window and efficient BATCH processing.
    """
    words = text.lower().split()
    found_matches = []

    # 1. Generate all candidate phrases and their metadata first
    candidate_phrases = []
    for window_size in window_sizes:
        if len(words) < window_size:
            continue
        for i in range(len(words) - window_size + 1):
            current_phrase = " ".join(words[i:i + window_size])
            candidate_phrases.append({
                "text_phrase": current_phrase,
                "start_index": i
            })

    if not candidate_phrases:
        return []

    # 2. Encode all candidate phrases in a single batch
    phrases_to_encode = [item['text_phrase'] for item in candidate_phrases]
    if debug:
        print(f"[DEBUG] Encoding {len(phrases_to_encode)} phrases in one batch...")

    all_embeddings = MODEL.encode(phrases_to_encode)

    # 3. Compute cosine similarity for all at once
    # This creates a matrix of [num_candidates x num_dubious_terms]
    similarity_matrix = cosine_similarity(all_embeddings, DUBIOUS_EMBEDDINGS)

    # 4. Process the results matrix
    for i, scores in enumerate(similarity_matrix):
        max_score = np.max(scores)

        if max_score > threshold:
            current_phrase = candidate_phrases[i]["text_phrase"]

            if debug:
                print("[DEBUG]", current_phrase, "---", is_sentence_legitimate(current_phrase))

            if legitimacy:
                if is_sentence_legitimate(current_phrase):
                    continue

            matched_index = np.argmax(scores)
            match_data = {
                "text_phrase": current_phrase,
                "similar_to": KNOWN_DUBIOUS_TERMS[matched_index],
                "score": float(max_score),
                "start_index": candidate_phrases[i]["start_index"]
            }
            found_matches.append(match_data)

    if not found_matches:
        return []

    # Sort by score in descending order (same as your original logic)
    found_matches.sort(key=lambda x: x['score'], reverse=True)

    final_matches = []
    seen_similar_to = set()
    for match in found_matches:
        if match['similar_to'] not in seen_similar_to:
            final_matches.append(match)
            seen_similar_to.add(match['similar_to'])

    # Sort by start index for consistent output (same as your original logic)
    final_matches.sort(key=lambda x: x['start_index'])

    return final_matches


def is_sentence_legitimate(sentence):
    """
    Checks if a sentence contains indicators of a specific, credible claim.
    Returns True if the claim appears legitimate, False otherwise.
    """
    # 1. Check for specific data (numbers, percentages, years)
    if re.search(r'\b(\d{4}|\d+%|\d{2,})\b', sentence):
        return True

    # 2. Check for named organizations or publications
    if re.search(r'\b(journal of|association|fda|cdc|who|organization|study in)\b', sentence, re.IGNORECASE):
        return True

    # 3. Check for cautious scientific language
    if re.search(r'\b(suggests|may help|potential|according to|trials)\b', sentence, re.IGNORECASE):
        return True

    return False


def find_similar_phrases_in_text_and_print(statement, legitimacy=True, debug=False):
    similar_phrases = find_similar_phrases_in_text(statement, legitimacy, debug)
    print(f"\n📄 Statement: {statement}")
    if similar_phrases:
        print(f"✅ Found {len(similar_phrases)} similar phrase:")
        for match in similar_phrases:
            print(f"    Phrase: {match['text_phrase']}")
            print(f"    Match : {match['similar_to']}")
            print(f"    Score : {match['score']:.2f}")
    else:
        print("❌ No dubious phrase found")


def calculate_trust_score(text, matches, penalty_multiplier=5):
    word_count = len(text.split())
    if word_count == 0:
        return 1.0

    total_penalty_score = sum(match['score'] for match in matches)

    normalized_penalty = (total_penalty_score / word_count) * penalty_multiplier

    trust_score = max(0.0, 1.0 - normalized_penalty)

    return trust_score


def find_similar_phrases_in_text_and_json(statement, legitimacy=True, debug=False):
    similar_phrases = find_similar_phrases_in_text(statement, legitimacy, debug)
    trust_score = calculate_trust_score(statement, similar_phrases)
    result = {
        "statement": statement,
        "trust_score": round(trust_score, 4),
        "similar_phrases": similar_phrases
    }
    return result


# test
sample_paragraph = """
Miracle Cure !! Our amazing fix for pain is something you have to try. We promise you'll see a change,
and experts say it works. This is the hidden recipe for success.
"""

find_similar_phrases_in_text_and_print(sample_paragraph, legitimacy=True, debug=False)

print(" *** COMPLETE LOAD: phrase_matching.py *** ")


def post():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400
    input_text = data["text"]
    result = find_similar_phrases_in_text_and_json(input_text, legitimacy=True)
    return json.dumps(result, indent=4), 200