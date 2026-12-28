# Max Lindenberger · Slides 1–3

How much can the generator answer from memory?

1. Load the [shared checkpoint](../shared/models.json) and call its [BART](https://aclanthology.org/2020.acl-main.703/) generator directly on each [question](../shared/questions.jsonl).
2. Use [greedy decoding](../README.md#shared-settings). Save `predictions.jsonl` with no passages and zero searches.
3. [Score the answers](../README.md#score-a-run) and send Krist the predictions.

Call this “RAG generator, question only”. BART learned with retrieval during [fine-tuning](https://arxiv.org/pdf/2005.11401#page=3).
