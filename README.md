# Group 7 · Retrieval-Augmented Generation

How does access to Wikipedia affect a model’s answers? We study retrieval depth, changes in knowledge over time and query rewriting with the same frozen [RAG-Sequence checkpoint](https://huggingface.co/facebook/rag-sequence-nq/tree/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd). The project builds on [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401). [The authors](https://arxiv.org/pdf/2005.11401#page=3) fine-tuned the question encoder and BART.

| Experiment | Author | Comparison |
|---|---|---|
| [BART baseline](01-baseline/) | Max Landenberger | The generator answers without Wikipedia |
| [Wikipedia retrieval](02-rag/) | Krist Nikolli | 5 vs. 50 passages and the baseline |
| [Index swap](03-index-swap/) | Michael Hagmann | December 2016 vs. December 2018 |
| [Adaptive retrieval](04-agent/) | Max Stolba | One search vs. an optional second search |

## Data and evaluation

The baseline, retrieval and adaptive search experiments share [200 questions](shared/questions.jsonl) from [Natural Questions](https://github.com/google-research-datasets/natural-questions). The [sampling script](shared/prepare_questions.py) draws from the 3,610 rows in the [DPR test file](https://dl.fbaipublicfiles.com/dpr/data/retriever/nq-test.qa.csv) without replacement using seed 7. The index swap uses separate questions about leadership changes.

[Normalized exact match](shared/score.py) is the percentage of predictions matching any accepted answer after [normalization](https://rajpurkar.github.io/SQuAD-explorer/dataset/evaluate-v1.1.py). Empty predictions count as misses.

[Dataset paper](https://aclanthology.org/Q19-1026/) · [DPR release](https://github.com/facebookresearch/DPR) · [Why we chose these settings](shared/models.md) · [Shared RAG code](shared/rag.py)
