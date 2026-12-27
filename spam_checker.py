from pathlib import Path
import re

DATA_FILE = Path(__file__).with_name("messages.txt")


def spam_score(message):
    """Return a score from hand-written keyword and pattern rules."""
    text = message.lower()
    score = 0

    # Rule 1: prize, winner, or reward language is common in unsolicited scams.
    if any(word in text for word in ("winner", "won", "prize", "reward", "bonus")):
        score += 2

    # Rule 2: pressure and urgency language is a common spam tactic.
    if any(word in text for word in ("urgent", "final warning", "limited offer",
                                     "before midnight", "expires today", "now!")):
        score += 1

    # Rule 3: requests to claim, apply, register, or confirm can indicate a lure.
    if any(phrase in text for phrase in ("claim", "apply now", "register today",
                                         "confirm your", "verify your")):
        score += 1

    # Rule 4: suspicious financial promises or requests add stronger evidence.
    if any(phrase in text for phrase in ("guaranteed loan", "double your money",
                                         "cash prize", "bank details", "cash reward")):
        score += 2

    # Rule 5: links can lead to phishing or deceptive offer pages.
    if re.search(r"https?://|www\.", text):
        score += 2

    # Rule 6: unsolicited contact numbers and short-code calls to action are suspicious.
    if re.search(r"\b\d{10,}\b", text) or re.search(r"\btext\s+(yes|win)\s+to\s+\d+", text):
        score += 1

    # Rule 7: repeated exclamation marks and shouting are weak supporting signals.
    if "!!!" in text or (len(message) > 0 and message.isupper()):
        score += 1

    return score


def predict(message):
    """Classify a message using the fixed, hand-written score threshold."""
    return "spam" if spam_score(message) >= 3 else "ham"


def load_messages(path=DATA_FILE):
    """Read tab-separated labels and message text, validating every row."""
    rows = []
    with path.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.rstrip("\n\r")
            if not line:
                continue
            try:
                label, message = line.split("\t", 1)
            except ValueError as exc:
                raise ValueError(f"Line {line_number} must contain a tab separator") from exc
            if label not in {"spam", "ham"}:
                raise ValueError(f"Line {line_number} has invalid label: {label!r}")
            rows.append((label, message))
    if not rows:
        raise ValueError("messages.txt contains no labelled messages")
    return rows


def main():
    rows = load_messages()
    correct = 0
    false_alarms = 0
    misses = 0
    wrong = []

    for true_label, message in rows:
        guess = predict(message)
        if guess == true_label:
            correct += 1
        else:
            wrong.append((true_label, guess, message))
            if true_label == "ham" and guess == "spam":
                false_alarms += 1
            elif true_label == "spam" and guess == "ham":
                misses += 1

    total = len(rows)
    accuracy = correct / total * 100

    print("RULE-BASED SPAM CHECKER RESULTS")
    print("=" * 34)
    print(f"Correct guesses: {correct} out of {total}")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"False alarms (ham guessed as spam): {false_alarms}")
    print(f"Misses (spam guessed as ham): {misses}")
    print(f"Wrong guesses: {len(wrong)}")

    if wrong:
        print("\nMISCLASSIFIED MESSAGES")
        for true_label, guess, message in wrong:
            print(f"- Message: {message}")
            print(f"  True label: {true_label} | Guess: {guess}")
    else:
        print("\nNo misclassified messages.")


if __name__ == "__main__":
    main()
