import json
import re
import string
import sys
from pathlib import Path


def normalize(text):
    # removing articels is standard in qa
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\b(a|an|the)\b", " ", text)
    return " ".join(text.split())


def exact_match(prediction, answers):
    prediction = normalize(prediction)
    return bool(prediction) and any(prediction == normalize(a) for a in answers)


def covered(hits, answers):
    # Match whole words, so "Sal" doesn't match "Salzburg".
    aliases = [normalize(a) for a in answers]
    for hit in hits:
        text = " " + normalize(hit["text"]) + " "
        if any(a and f" {a} " in text for a in aliases):
            return True
    return False


if __name__ == "__main__":
    with open("shared/questions.jsonl") as file:
        questions = [json.loads(line) for line in file]

    with open(sys.argv[1]) as file:
        predictions = [json.loads(line) for line in file]

    answers = {q["id"]: q["answers"] for q in questions}

    correct = 0
    for p in predictions:
        if exact_match(p["prediction"], answers[p["id"]]):
            correct += 1

    print(f"Exact Match: {correct / len(questions):.2%}")
