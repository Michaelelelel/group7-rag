"""Rebuild one shared, shuffled Wikipedia pool from the DPR NQ development file."""
import gzip
from urllib.parse import quote
import hashlib
import json
import random
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
URL = "https://dl.fbaipublicfiles.com/dpr/data/retriever/biencoder-nq-dev.json.gz"
DATA = ROOT / "data"


def records(path):
    # The pinned file has one indented top-level object per question.
    with gzip.open(path, "rt", encoding="utf8") as stream:
        lines = []
        for line in stream:
            if line.startswith("    {"):
                lines = []
            lines.append(line)
            if line.startswith("    }"):
                yield json.loads("".join(lines).strip().rstrip(","))


def prepare(path):
    DATA.mkdir(exist_ok=True)
    if not path.exists():
        print("Downloading DPR NQ dev (245 MiB)")
        urllib.request.urlretrieve(URL, path)
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024**2), b""):
            digest.update(chunk)
    if digest.hexdigest() != "b583e78adcad00fbd4b421f691fac60e477c30a1b142fbcba1cf24b3a782f621":
        raise ValueError("Wrong or incomplete DPR file. Check the source before retrying.")
    rng = random.Random(7)
    candidates = []
    for i, row in enumerate(records(path)):
        pos = row["positive_ctxs"]
        neg = row["hard_negative_ctxs"] + row["negative_ctxs"]
        if pos and len(neg) >= 9 and row["answers"]:
            candidates.append((i, row["question"], row["answers"], pos[0], neg[:20]))
    print("Eligible",len(candidates),"of",i+1)
    rng.shuffle(candidates)
    questions, docs, seen = [], {}, set()
    texts = set()
    for i, q, answers, pos, neg in candidates:
        pid = str(pos["passage_id"])
        if pid in docs or q in seen or pos["text"] in texts:
            continue
        batch = {pid: pos}
        for item in neg:
            key = str(item["passage_id"])
            if (key not in docs and key not in batch and item["text"] not in texts
                    and all(item["text"] != v["text"] for v in batch.values())):
                batch[key] = item
            if len(batch) == 10:
                break
        if len(batch) == 10:
            docs.update(batch)
            texts.update(v["text"] for v in batch.values())
            seen.add(q)
            questions.append(dict(id=f"nq-{i}", question=q, answers=answers, support=pid, source_row=i, distractors=list(batch)[1:]))
        if len(questions) == 50:
            break
    assert len(questions) == 50 and len(docs) == 500
    passages = [dict(id=k, title=v["title"], text=v["text"],
                     source="https://en.wikipedia.org/wiki/"+quote(v["title"].replace(" ", "_"))) for k,v in docs.items()]
    rng.shuffle(passages)
    for name, rows in (("questions", questions), ("passages", passages)):
        content = "".join(json.dumps(r, ensure_ascii=False)+"\n" for r in rows).encode()
        checksum = hashlib.sha256(content).hexdigest()
        manifest = ROOT / "sample.json"
        if manifest.exists() and json.loads(manifest.read_text())[name] != checksum:
            raise ValueError(f"{name} differs from the frozen sample")
        (DATA / (name+".jsonl")).write_bytes(content)
        print(name, len(rows), checksum)


if __name__ == "__main__":
    prepare(Path(sys.argv[1]) if len(sys.argv)>1 else DATA / "nq-dev.json.gz")
