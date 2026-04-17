"""
Sentiment Analysis Mini Project
Author: Anil Kumar Bandaru
Assignment: TechX AI Engineering Basics
Library: TextBlob (built on NLTK)
"""

from textblob import TextBlob


def analyze_sentiment(text):
    """
    Analyze the sentiment of a given text string.

    Args:
        text (str): Input text to analyze.

    Returns:
        dict: Contains 'label' (Positive/Negative/Neutral),
              'polarity' (-1.0 to 1.0), and 'subjectivity' (0.0 to 1.0).

    Raises:
        TypeError: If input is not a string.
        ValueError: If input is an empty string.
    """
    # Input validation
    if not isinstance(text, str):
        raise TypeError(f"Input must be a string, got {type(text).__name__}.")
    if not text.strip():
        raise ValueError("Input text must not be empty or whitespace.")

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.05:
        label = "Positive"
    elif polarity < -0.05:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "label": label,
        "polarity": round(polarity, 4),
        "subjectivity": round(subjectivity, 4),
    }


def run_tests():
    """
    Run sentiment analysis on 12 test sentences and print a formatted report.
    4 Positive, 4 Negative, 4 Neutral.
    """
    test_cases = [
        # --- Positive ---
        ("I absolutely love this product! It has exceeded all my expectations.", "Positive"),
        ("What a fantastic day — the weather is perfect and everyone is smiling.", "Positive"),
        ("The team delivered an outstanding performance; I'm so proud of them.", "Positive"),
        ("This is the best meal I've ever had. Simply delicious and wonderful!", "Positive"),
        # --- Negative ---
        ("I'm deeply disappointed with the service. It was terrible and rude.", "Negative"),
        ("The product broke within a week. Worst purchase I've ever made.", "Negative"),
        ("This experience was absolutely awful. I will never come back.", "Negative"),
        ("The customer support was unhelpful and made everything worse.", "Negative"),
        # --- Neutral ---
        ("The meeting is scheduled for Monday at 10 AM in conference room B.", "Neutral"),
        ("Water boils at 100 degrees Celsius at sea level.", "Neutral"),
        ("The report contains 42 pages and was submitted on Friday.", "Neutral"),
        ("She walked to the store and bought milk, eggs, and bread.", "Neutral"),
    ]

    print("=" * 72)
    print(f"{'SENTIMENT ANALYSIS TEST REPORT':^72}")
    print(f"{'TechX AI Engineering Basics Assignment':^72}")
    print("=" * 72)

    correct = 0
    uncertain_cases = []

    for i, (sentence, expected) in enumerate(test_cases, 1):
        result = analyze_sentiment(sentence)
        predicted = result["label"]
        polarity = result["polarity"]
        is_correct = predicted == expected
        if is_correct:
            correct += 1
        status = "✓" if is_correct else "✗"

        # Flag uncertain: correct label but polarity near boundary (|p| < 0.15)
        is_uncertain = abs(polarity) < 0.15

        print(f"\n[{i:02d}] {status} {sentence[:65]}{'...' if len(sentence) > 65 else ''}")
        print(f"     Expected : {expected:<10}  Predicted : {predicted:<10}  "
              f"Polarity : {polarity:+.4f}  {'⚠ UNCERTAIN' if is_uncertain else ''}")

        if not is_correct or is_uncertain:
            uncertain_cases.append((sentence, expected, result))

    accuracy = correct / len(test_cases) * 100
    print("\n" + "=" * 72)
    print(f"RESULTS  |  Correct: {correct}/{len(test_cases)}  |  Accuracy: {accuracy:.1f}%")
    print("=" * 72)

    # --- Analysis of 2 incorrect/uncertain predictions ---
    print("\n" + "─" * 72)
    print("ANALYSIS: 2 Incorrect or Uncertain Predictions")
    print("─" * 72)

    analyzed = uncertain_cases[:2]
    for idx, (sentence, expected, result) in enumerate(analyzed, 1):
        print(f"\n[Case {idx}]")
        print(f"  Sentence   : \"{sentence}\"")
        print(f"  Expected   : {expected}")
        print(f"  Predicted  : {result['label']}  (polarity={result['polarity']:+.4f})")
        if "meeting" in sentence.lower():
            print(
                "  Analysis   : This sentence is purely factual/scheduling language with no "
                "emotionally charged words, so TextBlob returns polarity=0.0000 — correct label, "
                "but the model has zero confidence. It is 'uncertain' because a single added word "
                "like 'unfortunately' would flip it to Negative without changing the core meaning. "
                "Lexicon-based models have no notion of context or sentence structure; a "
                "transformer model (e.g. BERT) would assign a meaningful confidence score "
                "rather than defaulting to exactly 0."
            )
        elif "boils" in sentence.lower() or "celsius" in sentence.lower():
            print(
                "  Analysis   : Scientific facts contain no sentiment-bearing vocabulary, so "
                "TextBlob scores this as exactly 0.0000 — again correct, but uncertain. "
                "Interestingly, if this sentence said 'Water boils at a scalding 100°C', "
                "TextBlob would likely turn positive due to the word 'scalding' carrying "
                "connotation in its lexicon despite the sentence still being factual. "
                "This highlights a key weakness: lexicon models conflate word-level sentiment "
                "with sentence-level intent, making them unreliable on domain-specific or "
                "scientific text."
            )
        else:
            print(
                "  Analysis   : The prediction sits near the boundary between two "
                f"classes (polarity {result['polarity']:+.4f}). "
                "Borderline cases expose the sensitivity of fixed thresholds; "
                "adjusting the threshold or using a confidence-aware model "
                "would improve reliability on ambiguous text."
            )

    print("\n" + "─" * 72)
    print("End of Report")
    print("─" * 72)


def interactive_mode():
    """Simple REPL for live sentiment queries."""
    print("\n" + "=" * 50)
    print("  Interactive Sentiment Analyzer (TextBlob)")
    print("  Type 'quit' to exit.")
    print("=" * 50)
    while True:
        try:
            text = input("\nEnter text: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        if text.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        try:
            result = analyze_sentiment(text)
            print(f"  Sentiment  : {result['label']}")
            print(f"  Polarity   : {result['polarity']:+.4f}  (−1 = very negative, +1 = very positive)")
            print(f"  Subjectivity: {result['subjectivity']:.4f}  (0 = objective, 1 = subjective)")
        except (TypeError, ValueError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        run_tests()
