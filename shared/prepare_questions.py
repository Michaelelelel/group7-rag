import ast
import csv
import json
import random
from pathlib import Path
from urllib.request import urlretrieve

url = "https://dl.fbaipublicfiles.com/dpr/data/retriever/nq-test.qa.csv"
source = Path("data/raw/nq-test.qa.csv")
source.parent.mkdir(parents=True, exist_ok=True)
if not source.exists():
    urlretrieve(url, source)

# DPR uses tabs despite the .csv extension.
with source.open(encoding="utf-8", newline="") as file:
    rows = list(csv.reader(file, delimiter="\t"))

random.seed(7)
indices = random.sample(range(len(rows)), 200)

with open("shared/questions.jsonl", "w", encoding="utf-8") as file:
    for i in indices:
        question, answers = rows[i]
        row = {"id": f"nq-test-{i}", "question": question, "answers": ast.literal_eval(answers)}
        file.write(json.dumps(row, ensure_ascii=False) + "\n")

print(f"Saved {len(indices)} of {len(rows)} questions to shared/questions.jsonl")
