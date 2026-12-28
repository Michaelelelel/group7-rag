# BART baseline

Max Lindenberger

The [BART](https://aclanthology.org/2020.acl-main.703/) generator receives each of the [200 questions](../shared/questions.jsonl) without retrieved passages. Comparing its answers with [RAG](../02-rag/) measures how much the same generator benefits from evidence at inference time. The generator was [fine-tuned with retrieval](https://arxiv.org/pdf/2005.11401#page=3).
