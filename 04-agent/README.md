# Adaptive retrieval

Max Stolba

This experiment tests whether a second search improves accuracy on the [same 200 questions](../shared/questions.jsonl). After the first search, [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28) decides whether to stop or rewrite the query once. RAG-Sequence answers the original question using five passages in both conditions.

[Query rewriting, Ma et al. (2023)](https://arxiv.org/abs/2305.14283) · [Qwen report](https://arxiv.org/abs/2412.15115)
