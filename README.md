# Group 7 · When does better evidence improve BART’s answers?

[Paper](https://arxiv.org/abs/2005.11401) · [Data and citations](shared/README.md) · [Model revisions](shared/models.json) · [Slide template](presentation/Group-7-RAG.pptx)

**Start independently.** Write your experiment in your folder. Click your name for the checklist. The guides supersede the draft slide labels.

| Owner | Question | Slides |
|---|---|---|
| [Max Lindenberger](01-baseline/) | What can BART answer from memory? | 1–3 |
| [Krist Nikolli](02-rag/) | Does retrieving more evidence help? | 4–5 |
| [Michael Hagmann](03-index-swap/) | Can we update knowledge without retraining? | 6–7 |
| [Max Stolba](04-agent/) | Can an agent find better evidence? | 8–9 |

## Shared setup

- **Data** · [50 questions](shared/data/questions.jsonl) and [500 Wikipedia passages](shared/data/passages.jsonl). Use the first five questions to debug. Keep all 50 for reporting. Only Michael needs separate dated questions.
- **Model** · Frozen `facebook/rag-sequence-nq`. BART always answers. Parts 2–4 use the checkpoint’s question encoder, `facebook/dpr-ctx_encoder-multiset-base` and exact inner-product search. Max Stolba adds Qwen for search decisions only.
- **Results** · Save one JSONL per condition with `id`, `prediction`, ranked `passage_ids`, `seconds` and `searches`. Keep failed IDs with empty predictions. Commit code, run command, results and one limitation.

## Deadlines

| By | Deliver |
|---|---|
| 28 Dec | Run a pilot and freeze settings. Michael verifies dated sources. |
| 8 Jan | Finish results and slides. Max L. sends predictions to Krist for paired analysis. |
| 14 Jan | Review in pairs 1↔2 and 3↔4. Rehearse 5 minutes each plus 15 minutes of discussion. |

Max L. assembles slides 1–9. Michael checks the public repo link and submission. Max Stolba closes with the four findings.
