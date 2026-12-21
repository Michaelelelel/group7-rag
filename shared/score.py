"""Local normalized exact match. Usage: python3 shared/score.py questions.jsonl predictions.jsonl"""
import json
import re
import string
import sys


def normalize(text):
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", text).split())


def load(path, field):
    rows = {}
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            key = row["id"]
            if not isinstance(key, str) or not key or key in rows:
                raise ValueError(f"{path}: invalid or duplicate ID {key!r}")
            value = row[field]
            if field == "answers" and (not isinstance(value, list) or not value):
                raise ValueError(f"{key}: expected a nonempty answer list")
            rows[key] = value
    return rows


if __name__ == "__main__":
    gold = load(sys.argv[1], "answers")
    predictions = load(sys.argv[2], "prediction")
    if not gold or gold.keys() != predictions.keys():
        raise ValueError(f"Expected matching nonempty IDs. Differences: {gold.keys() ^ predictions.keys()}")
    correct = 0
    for key, aliases in gold.items():
        answer = normalize(predictions[key])
        if answer and answer in {normalize(alias) for alias in aliases}:
            correct += 1
    print(f"Exact match: {correct}/{len(gold)} ({correct / len(gold):.1%})")
