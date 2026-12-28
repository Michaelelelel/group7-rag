# Group 7 · Retrieval-Augmented Generation

[Paper](https://arxiv.org/abs/2005.11401) · [Settings](shared/models.json)

| Who | Experiment | Needs |
|---|---|---|
| [Max Lindenberger](01-baseline/) | BART with the question alone | Shared questions |
| [Krist Nikolli](02-rag/) | RAG with 5 vs. 50 passages | 2018 Wikipedia |
| [Michael Hagmann](03-index-swap/) | Same questions against 2016 and 2018 Wikipedia | Two dated indexes and leadership questions |
| [Max Stolba](04-agent/) | One search vs. an optional second search | 2018 Wikipedia |

## Shared code

Parts 2–4 use [rag.py](shared/rag.py). Run from the project root on JaaS with Python 3.11.

```bash
python -m pip install -r shared/requirements.txt
python shared/download_wiki.py
python shared/rag.py
```

Download once per cache (88 GB). Skip the download if you have the files. The last command tests one question with five passages using the local Hugging Face cache.

```python
from shared.rag import load_model, load_wiki, search, answer

model, dpr, bart = load_model()
wiki = load_wiki()  # Or load_wiki("/path/to/shared/snapshot")
question = "Who wrote Les Misérables?"
hits = search(question, 5, model, dpr, wiki)
print(answer(question, hits, model, bart))
```

## Questions

Parts 1, 2 and 4 use [these 200 questions](shared/questions.jsonl). Feed only `question` to the model. Keep `id` to match results and `answers` for scoring.

We sampled 200 of 3,610 rows from the [DPR test file](https://dl.fbaipublicfiles.com/dpr/data/retriever/nq-test.qa.csv) to limit runtime. [The script](shared/prepare_questions.py) draws without replacement using seed 7. [Natural Questions](https://github.com/google-research-datasets/natural-questions) · [Dataset paper](https://aclanthology.org/Q19-1026/) · [DPR release](https://github.com/facebookresearch/DPR)

Rebuild the sample with `python shared/prepare_questions.py`.

## Shared settings

- Use [facebook/rag-sequence-nq](https://huggingface.co/facebook/rag-sequence-nq/tree/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd) as published. Keep weights frozen. [§2.4](https://arxiv.org/pdf/2005.11401#page=3)
- For the main QA run, retrieve 50 passages and generate one answer per passage greedily (1 beam, no sampling). [Appendix A](https://arxiv.org/pdf/2005.11401#page=17)
- Score every candidate against every passage. Sum the probabilities weighted by retrieval probability and pick the highest total. [Thorough decoding, §2.5](https://arxiv.org/pdf/2005.11401#page=4)
- The [checkpoint](https://huggingface.co/facebook/rag-sequence-nq/blob/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd/config.json) gives us the 50-token decoder limit and the 5-passage comparison.

## Check index memory on JaaS

```bash
python -m pip install -r shared/requirements.txt
python shared/test_wiki.py
```

This caches the 2.87 GB [index](02-rag/), searches once with a random vector and prints peak RAM. It skips model weights and passage text.

## Score a run

Save one JSONL per condition with one row per question. Include `id`, `prediction`, `passage_ids`, `searches` and `seconds`. A prediction must match one accepted answer after [normalization](https://rajpurkar.github.io/SQuAD-explorer/dataset/evaluate-v1.1.py). Empty predictions count as misses. [QA metric, §3.1](https://arxiv.org/pdf/2005.11401#page=4)

```bash
python shared/score.py 01-baseline/predictions.jsonl
```
