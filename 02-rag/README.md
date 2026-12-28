# Krist Nikolli · Wikipedia retrieval

1. Run the [shared example](../README.md#shared-code). Check that the top passage matches the question.
2. Run the [200 questions](../shared/questions.jsonl) at k = 5 and k = 50. Change only k. Save `predictions_k5.jsonl` and `predictions_k50.jsonl`.
3. Compare [exact match](../README.md#score-a-run), mean seconds per question and how often the passages contain an accepted answer. Inspect failures where the answer was present.
4. Once Max L. has predictions, match by ID and count gains and losses at k = 50.

Select the multiset index explicitly. We use compression to save RAM and nprobe = 64 from the [index builder](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py). The [paper](https://arxiv.org/pdf/2005.11401#page=4) used HNSW, so retrieved passages may differ.

[DPR paper](https://aclanthology.org/2020.emnlp-main.550/) · [Original Wikipedia passages](https://dl.fbaipublicfiles.com/dpr/wikipedia_split/psgs_w100.tsv.gz)

[compressed FAISS index](https://huggingface.co/datasets/facebook/wiki_dpr/resolve/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/index/psgs_w100.multiset.IVF4096_HNSW128_PQ128-IP-train.faiss) and [157 passage files](https://huggingface.co/datasets/facebook/wiki_dpr/tree/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/data/psgs_w100/multiset)
