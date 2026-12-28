# Max Stolba · Slides 8–9

Does a second search improve the answer?

1. Use Krist’s [Wikipedia files](../02-rag/) and the [200 questions](../shared/questions.jsonl). Run one search per question with k = 5.
2. Repeat with the same k. After the first five hits, let [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28) stop or rewrite the query once.
3. In both runs, [RAG-Sequence](../README.md#shared-settings) answers the original question using the final five hits. Report [exact match](../README.md#score-a-run), mean searches and mean seconds per question.

[Ma et al.](https://arxiv.org/abs/2305.14283) motivate query rewriting. The optional second search is our extension. [Qwen report](https://arxiv.org/abs/2412.15115)
