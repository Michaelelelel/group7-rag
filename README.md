# Group 7 · Retrieval-Augmented Generation

How does access to Wikipedia change what a frozen model can answer?

[Paper](https://arxiv.org/abs/2005.11401) · [Settings](shared/models.json) · [Slide template](presentation/Group-7-RAG.pptx)

Use the settings below. Slides 5–8 and 10 still show the earlier plan.

| Who | Experiment | Needs |
|---|---|---|
| [Max Lindenberger](01-baseline/) | BART with the question alone | Shared questions |
| [Krist Nikolli](02-rag/) | RAG with 5 vs. 50 passages | Wikipedia. Max’s predictions for the final comparison |
| [Michael Hagmann](03-index-swap/) | Same questions against 2016 and 2018 Wikipedia | Two dated indexes and leadership questions |
| [Max Stolba](04-agent/) | One search vs. an optional second search | Same Wikipedia files as Krist |

## Questions

Parts 1, 2 and 4 use [these 200 questions](shared/questions.jsonl). Feed only `question` to the model. Keep `id` to match results and `answers` for scoring.

We sampled 200 of 3,610 rows from the [DPR test file](https://dl.fbaipublicfiles.com/dpr/data/retriever/nq-test.qa.csv) to limit runtime. [The script](shared/prepare_questions.py) draws without replacement using seed 7. For example, `nq-test-1326` is row 1326 counting from zero. [Natural Questions](https://github.com/google-research-datasets/natural-questions) · [Dataset paper](https://aclanthology.org/Q19-1026/) · [DPR release](https://github.com/facebookresearch/DPR)

The sample is ready. To rebuild it from the project root, run `python shared/prepare_questions.py`.

## Shared settings

- Use [facebook/rag-sequence-nq](https://huggingface.co/facebook/rag-sequence-nq/tree/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd) as published. The authors fine-tuned the question encoder and BART. We freeze both. [§2.4](https://arxiv.org/pdf/2005.11401#page=3)
- For the main QA run, retrieve 50 passages and generate one answer per passage greedily (1 beam, no sampling). The authors found no QA gain from beam search. [Appendix A](https://arxiv.org/pdf/2005.11401#page=17)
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
