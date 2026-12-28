import json
from bisect import bisect_right
from pathlib import Path

import faiss
import pyarrow.parquet as pq
import torch
from huggingface_hub import snapshot_download
from transformers import BartTokenizer, DPRQuestionEncoderTokenizer, RagSequenceForGeneration

shared = Path(__file__).parent
config = json.loads((shared / "models.json").read_text())


def load_model():
    checkpoint = config["rag"]
    name = checkpoint["id"]
    revision = checkpoint["revision"]
    dpr = DPRQuestionEncoderTokenizer.from_pretrained(name, revision=revision, subfolder="question_encoder_tokenizer")
    bart = BartTokenizer.from_pretrained(name, revision=revision, subfolder="generator_tokenizer")
    model = RagSequenceForGeneration.from_pretrained(name, revision=revision)
    model.to("cuda" if torch.cuda.is_available() else "cpu").eval()
    return model, dpr, bart


def load_index(index_path, passage_files):
    index = faiss.read_index(str(index_path))
    faiss.ParameterSpace().set_index_parameter(index, "nprobe", config["retrieval"]["nprobe"])

    # FAISS row numbers continue across Parquet files and row groups.
    groups = []
    offset = 0
    for path in sorted(passage_files):
        metadata = pq.read_metadata(path)
        for group in range(metadata.num_row_groups):
            groups.append((offset, path, group))
            offset += metadata.row_group(group).num_rows
    if offset != index.ntotal:
        raise ValueError(f"{offset} passages for {index.ntotal} vectors")
    return index, groups


def load_wiki(folder=None):
    wiki = config["wiki"]
    if folder is None:
        folder = snapshot_download(wiki["id"], repo_type="dataset", revision=wiki["revision"], local_files_only=True)
    folder = Path(folder)
    return load_index(folder / wiki["index"], folder.glob(wiki["passages"]))


@torch.inference_mode()
def search(query, k, model, dpr, corpus):
    index, groups = corpus
    tokens = dpr(query, return_tensors="pt").to(model.device)
    vector = model.question_encoder(**tokens).pooler_output
    scores, rows = index.search(vector.float().cpu().numpy(), k)

    hits = []
    for row, score in zip(rows[0], scores[0]):
        if row < 0:
            raise ValueError("FAISS returned fewer passages than requested")
        position = bisect_right(groups, row, key=lambda group: group[0]) - 1
        start, path, group = groups[position]
        with pq.ParquetFile(path) as file:
            table = file.read_row_group(group, columns=["title", "text"])
        passage = table.slice(int(row - start), 1).to_pylist()[0]
        hits.append(dict(row=int(row), score=float(score), **passage))
    return hits


@torch.inference_mode()
def answer(question, hits, model, bart):
    settings = model.config
    contexts = []
    for hit in hits:
        title = hit["title"].strip('"')
        text = title + settings.title_sep + hit["text"] + settings.doc_sep + question
        contexts.append((settings.generator.prefix or "") + text)
    tokens = bart(contexts, padding=True, truncation=True, max_length=settings.max_combined_length,
                  return_tensors="pt").to(model.device)
    scores = torch.tensor([[hit["score"] for hit in hits]], device=model.device)
    candidates = model.generator.generate(**tokens, **config["generation"])

    # Score one candidate at a time across all passages to limit GPU memory.
    losses = []
    candidates = candidates.unique(dim=0)
    for candidate in candidates:
        result = model(context_input_ids=tokens.input_ids, context_attention_mask=tokens.attention_mask,
                       doc_scores=scores, labels=candidate.unsqueeze(0), n_docs=len(hits),
                       exclude_bos_score=True)
        losses.append(result.loss.item())
    best = candidates[losses.index(min(losses))]
    return bart.decode(best, skip_special_tokens=True).strip()


if __name__ == "__main__":
    corpus = load_wiki()
    model, dpr, bart = load_model()
    with (shared / "questions.jsonl").open() as file:
        question = json.loads(next(file))["question"]
    hits = search(question, 5, model, dpr, corpus)
    print(question)
    print(hits[0])
    print(answer(question, hits, model, bart))
