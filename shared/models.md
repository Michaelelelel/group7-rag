# Why we chose these settings

We followed [Lewis et al., Appendix A](https://arxiv.org/pdf/2005.11401#page=17) for RAG-Sequence QA with 50 passages (`k = 50`), greedy generation (`num_beams = 1`, `do_sample = false`) and thorough decoding.

- **200 questions** keep compute costs manageable. Seed 7 makes the [sample](prepare_questions.py) reproducible.
- **5 passages** give us a comparison with the [checkpoint default](https://huggingface.co/facebook/rag-sequence-nq/blob/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd/config.json). We also kept its 50-token answer limit.
- The **compressed [Wikipedia index](https://huggingface.co/datasets/facebook/wiki_dpr)** saves RAM. We kept the [index builder’s](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py) inner product search and `nprobe = 64`.
- **[DPR multiset](https://huggingface.co/facebook/dpr-ctx_encoder-multiset-base)** keeps passage encoding consistent across both Wikipedia snapshots.
- We chose **[Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)** because it is instruction-tuned. It decides whether to rewrite the query. RAG answers the question.
- We [pin the versions](models.json) so everyone uses the same models and data.
