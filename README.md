# Sentiment Analysis Mini Project
**TechX AI Engineering Basics Assignment**
**Author:** Anil Kumar Bandaru

---

## Overview

A Python script that accepts text input and returns its sentiment — **Positive**, **Negative**, or **Neutral** — using **TextBlob**, a lightweight NLP library built on NLTK's lexicon.

---

## Features

- Sentiment classification: Positive / Negative / Neutral
- Polarity score (−1.0 to +1.0) and subjectivity score (0.0 to 1.0)
- Input validation for empty and non-string inputs
- Test suite with 12 sentences (4 positive, 4 negative, 4 neutral)
- Analysis of uncertain/incorrect predictions
- Optional interactive REPL mode

---

## Setup & Run Instructions

### 1. Prerequisites
- Python 3.8+

### 2. Install dependencies
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### 3. Run the test suite (12 sentences + analysis report)
```bash
python sentiment_analyzer.py
```

### 4. Run in interactive mode (live input)
```bash
python sentiment_analyzer.py --interactive
```

---

## How It Works

TextBlob computes a **polarity score** for each word using its built-in lexicon, then averages across all words in the sentence.

| Polarity Range | Label    |
|----------------|----------|
| > 0.05         | Positive |
| < −0.05        | Negative |
| −0.05 to 0.05  | Neutral  |

---

## Sample Output

```
[01] ✓ I absolutely love this product! It has exceeded all my expectations.
     Expected : Positive    Predicted : Positive    Polarity : +0.5250

[05] ✓ I'm deeply disappointed with the service. It was terrible and rude.
     Expected : Negative    Predicted : Negative    Polarity : -0.5375

[09] ✓ The meeting is scheduled for Monday at 10 AM in conference room B.
     Expected : Neutral     Predicted : Neutral     Polarity : +0.0000

RESULTS  |  Correct: 12/12  |  Accuracy: 100.0%
```

---

## Project Structure

```
sentiment_project/
├── sentiment_analyzer.py   # Main script
├── requirements.txt        # Dependencies
└── README.md               # This file
```
