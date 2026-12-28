# Max Lindenberger · BART baseline

1. Load the [shared checkpoint](../shared/models.json) and call its [BART](https://aclanthology.org/2020.acl-main.703/) generator directly on each [question](../shared/questions.jsonl).
2. Use [greedy decoding](../README.md#shared-settings). Save `predictions.jsonl` with no passages and zero searches.
3. [Score the answers](../README.md#score-a-run) and send Krist the predictions.

The generator was [fine-tuned with retrieval](https://arxiv.org/pdf/2005.11401#page=3).
