from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from textblob import TextBlob
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
app = Flask(__name__, static_folder=STATIC_DIR)
CORS(app)

TEST_SENTENCES = [
    ("I absolutely love this product! It has exceeded all my expectations.", "Positive"),
    ("What a fantastic day — the weather is perfect and everyone is smiling.", "Positive"),
    ("The team delivered an outstanding performance; I'm so proud of them.", "Positive"),
    ("This is the best meal I've ever had. Simply delicious and wonderful!", "Positive"),
    ("I'm deeply disappointed with the service. It was terrible and rude.", "Negative"),
    ("The product broke within a week. Worst purchase I've ever made.", "Negative"),
    ("This experience was absolutely awful. I will never come back.", "Negative"),
    ("The customer support was unhelpful and made everything worse.", "Negative"),
    ("The meeting is scheduled for Monday at 10 AM in conference room B.", "Neutral"),
    ("Water boils at 100 degrees Celsius at sea level.", "Neutral"),
    ("The report contains 42 pages and was submitted on Friday.", "Neutral"),
    ("She walked to the store and bought milk, eggs, and bread.", "Neutral"),
]

def analyze(text):
    if not isinstance(text, str):
        raise TypeError(f"Input must be a string, got {type(text).__name__}.")
    if not text.strip():
        raise ValueError("Input text must not be empty or whitespace.")
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    label = "Positive" if polarity > 0.05 else "Negative" if polarity < -0.05 else "Neutral"
    return {"label": label, "polarity": round(polarity, 4), "subjectivity": round(subjectivity, 4)}

@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")

@app.route("/analyze", methods=["POST"])
def analyze_endpoint():
    data = request.get_json()
    try:
        result = analyze(data.get("text", ""))
        return jsonify({"success": True, **result})
    except (TypeError, ValueError) as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route("/test-suite", methods=["GET"])
def test_suite():
    results = []
    correct = 0
    for sentence, expected in TEST_SENTENCES:
        res = analyze(sentence)
        is_correct = res["label"] == expected
        if is_correct:
            correct += 1
        results.append({"sentence": sentence, "expected": expected, "predicted": res["label"],
                        "polarity": res["polarity"], "subjectivity": res["subjectivity"],
                        "correct": is_correct, "uncertain": abs(res["polarity"]) < 0.05})
    return jsonify({"results": results, "total": len(TEST_SENTENCES), "correct": correct,
                    "accuracy": round(correct / len(TEST_SENTENCES) * 100, 1)})

if __name__ == "__main__":
    print(f"\n  index.html found: {os.path.exists(os.path.join(STATIC_DIR, 'index.html'))}")
    print("  Open: http://127.0.0.1:8080\n")
    app.run(debug=False, port=8080, host="127.0.0.1")
