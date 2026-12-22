# Group 7 · Retrieval-Augmented Generation

[Paper](https://arxiv.org/abs/2005.11401) · [Questions](shared/questions.jsonl) · [Models](shared/models.json) · [Sources](shared/sources.json) · [Slides](presentation/Group-7-RAG.pptx)

| Owner | Experiment | Metrics |
|---|---|---|
| [Max Lindenberger](01-baseline/) | BART, question only | Exact match |
| [Krist Nikolli](02-rag/) | RAG, five Wikipedia passages | Exact match, gains and losses vs. BART |
| [Michael Hagmann](03-index-swap/) | RAG, old vs. updated vs. conflicting evidence | Correct switches, newer answer rate |
| [Max Stolba](04-agent/) | Fixed search vs. optional second search | Exact match, searches and time per question |

## Shared settings

- All parts use frozen `facebook/rag-sequence-nq`. BART generates answers with 3 beams, maximum length 20 and sampling off.
- Parts 1, 2 and 4 use the same 200 Natural Questions test IDs. Use accepted answers only for scoring.
- Parts 2 and 4 share the compressed `facebook/wiki_dpr` multiset index. Retrieve five passages by inner product with `nprobe=64`.
- Save one JSONL per condition with `id`, `prediction`, `passage_ids`, `searches` and `seconds`. Score empty predictions as misses.

```bash
python3 shared/score.py shared/questions.jsonl 01-baseline/predictions.jsonl
```
