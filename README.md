# Sentiment Analyzer — TechX Assignment

A small sentiment analysis project (TechX AI Engineering Basics) that demonstrates a lightweight NLP pipeline using TextBlob. This repository contains:

- A command-line sentiment analyzer and test harness (`sentiment_analyzer.py`).
- A minimal Flask API and single-page UI served from `static/index.html` (`app.py`).
- Requirements pinned in `requirements.txt`.

## Quick overview

- The analysis uses TextBlob (lexicon-based) to compute a polarity (−1.0 to +1.0) and subjectivity (0.0 to 1.0).
- Labels are assigned with simple thresholds:
  - polarity > 0.05  => Positive
  - polarity < -0.05 => Negative
  - otherwise        => Neutral

## Files of interest

- `sentiment_analyzer.py` — CLI test-suite + interactive REPL and the `analyze_sentiment` function.
- `app.py` — Flask application that exposes a JSON API and serves the Web UI from `static/index.html`.
- `static/index.html` — Frontend UI to enter text and see results (also a copy at the project root `index.html`).
- `requirements.txt` — Python dependencies used by the project.

## Prerequisites

- Python 3.8 or newer (macOS: use `python3` and `pip3`).
- Recommended: create and use a virtual environment to avoid global package conflicts.

## Local setup (macOS / zsh)

Open a terminal in the project root (`/Users/anilkumar/Downloads/TECHX_Assignment`) and run:

```bash
# 1) Create & activate a venv (optional but recommended)
python3 -m venv .venv
source .venv/bin/activate

# 2) Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 3) Download TextBlob corpora (required by TextBlob for some features)
python -m textblob.download_corpora
```

Note: If you see errors about missing corpora (lookup or tokenizer issues), running the `download_corpora` command above fixes them.

## Running the CLI analyzer and tests

- Run the built-in test suite (prints a short report and an analysis):

```bash
python sentiment_analyzer.py
```

- Run the interactive REPL to query single sentences:

```bash
python sentiment_analyzer.py --interactive
```

Both modes use the same `analyze_sentiment(text)` function implemented in the file.

## Running the Flask web app (UI + API)

The Flask app serves the UI and exposes two API endpoints. Start it with:

```bash
python app.py
```

By default the server binds to `127.0.0.1:8080`. After starting, open the UI in your browser:

http://127.0.0.1:8080

### API endpoints

- POST /analyze
  - Description: analyze a single piece of text
  - Request: JSON body { "text": "Your text here" }
  - Response (success):

```json
{
  "success": true,
  "label": "Positive",
  "polarity": 0.5231,
  "subjectivity": 0.6000
}
```

  - Response (error, e.g. empty text or wrong type): HTTP 400 with { "success": false, "error": "message" }

- GET /test-suite
  - Description: runs the internal test sentences and returns JSON results + accuracy.
  - Response example snippet:

```json
{
  "results": [ { "sentence": "...", "expected": "Positive", "predicted": "Positive", "polarity": 0.52, "subjectivity": 0.6, "correct": true, "uncertain": false }, ... ],
  "total": 12,
  "correct": 10,
  "accuracy": 83.3
}
```

### Example curl

```bash
curl -X POST -H "Content-Type: application/json" -d '{"text":"I love this product"}' http://127.0.0.1:8080/analyze
```

## Notes & troubleshooting

- If you get an ImportError for `textblob` or `flask`, ensure your virtualenv is activated and `pip install -r requirements.txt` completed successfully.
- If TextBlob complains about missing corpora (tokenizers/wordlists), run: `python -m textblob.download_corpora`.
- If port 8080 is already in use, either stop the process using it or edit `app.py` to change the `port=` argument before starting.
- The UI will display a warning if the API is not reachable; make sure `app.py` is running when you open the web page.

## Development notes

- The sentiment logic lives in `sentiment_analyzer.py` and `app.py` calls a small `analyze(text)` wrapper that uses the same TextBlob method — this simplifies testing and reuse.
- Error handling: both CLI and API validate that the input is a non-empty string and return helpful error messages on invalid input.

## License & Attribution

This is an educational assignment/submission for TechX. Author: Anil Kumar Bandaru.

---

If you want, I can also:
- Add a small automated test file (pytest) that asserts the analyzer's output for a few sentences.
- Add a simple Makefile or scripts to speed up setup (venv creation / corpora download).

Tell me which follow-up you'd like and I'll implement it.
