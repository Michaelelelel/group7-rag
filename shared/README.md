# Data and methods

## What to load

| File | Use |
|---|---|
| [questions.jsonl](data/questions.jsonl) | Pass only `question` to the model. Keep `answers`, `support`, `distractors` and `source_row` for evaluation. |
| [passages.jsonl](data/passages.jsonl) | Encode every title and text once. Search **all 500** passages for every question. Keep IDs for tracing hits. |
| [models.json](models.json) | Load the listed Hugging Face revisions. Use the same frozen BART weights and decoding settings in all parts. |

Feed each hit separately as `title / text // question` to RAG-Sequence with its inner-product score. Set both the generation argument and RAG config `n_docs` to the number retrieved. Use the original question for generation.

## Sample and limitations

We use [DPR’s NQ development file](https://dl.fbaipublicfiles.com/dpr/data/retriever/biencoder-nq-dev.json.gz) [1–2]. Each question retains its original wording, aliases and zero-based source row. Each passage retains its DPR ID, title and text. Article links credit Wikipedia contributors. Current pages may differ from the archived text.

[Sampling script](prepare.py) shuffles 6,515 records with seed 7. It takes the first 50 distinct eligible questions with one unused first positive and nine unused distractors from the first 20 negatives, hard negatives first. It removes duplicate passage IDs and texts and shuffles the pool. Rebuild optionally with `python3 shared/prepare.py` and verify [checksums](sample.json).

This is a small, evidence-enriched development sample. The full Wikipedia benchmark is harder. A labeled positive may be incomplete and other passages may also support an answer. Historical answers follow the dataset. Report counts and paired changes without claiming general superiority.

## Score

```bash
python3 shared/score.py shared/data/questions.jsonl 01-baseline/predictions.jsonl
```

Use one prediction per ID. Normalized exact match [5] ignores case, ASCII punctuation, English articles and extra spaces. Accept any listed alias. Review plausible misses separately, especially apostrophe spacing in nq-6440 and nq-5164. Keep references fixed.

## Cite on slides

1. Kwiatkowski et al. (2019), [Natural Questions](https://aclanthology.org/Q19-1026/). Original questions and annotations.
2. Karpukhin et al. (2020), [Dense Passage Retrieval](https://aclanthology.org/2020.emnlp-main.550/) and [DPR data preparation](https://github.com/facebookresearch/DPR). Wikipedia contributors, [reuse terms](https://en.wikipedia.org/wiki/Wikipedia:Reusing_Wikipedia_content), [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/). Keep attribution with excerpts.
3. Lewis et al. (2020), [RAG](https://arxiv.org/abs/2005.11401), §§2 and 4.5. [RAG checkpoint](https://huggingface.co/facebook/rag-sequence-nq) and [DPR encoder](https://huggingface.co/facebook/dpr-ctx_encoder-multiset-base).
4. Lewis et al. (2020), [BART](https://aclanthology.org/2020.acl-main.703/). Generator architecture.
5. Rajpurkar et al. (2016), [SQuAD](https://aclanthology.org/D16-1264/) and [evaluation script](https://rajpurkar.github.io/SQuAD-explorer/dataset/evaluate-v1.1.py). Exact match convention.
6. Qwen Team, [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct). The follow-up search experiment is our extension.
