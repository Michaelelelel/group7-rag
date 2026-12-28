# Krist Nikolli · Slides 4–5

Does retrieval help? Does increasing the passage count justify the extra time?

1. [Check memory](../README.md#check-index-memory-on-jaas). Share the [compressed FAISS index](https://huggingface.co/datasets/facebook/wiki_dpr/resolve/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/index/psgs_w100.multiset.IVF4096_HNSW128_PQ128-IP-train.faiss) and [157 passage files](https://huggingface.co/datasets/facebook/wiki_dpr/tree/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/data/psgs_w100/multiset) with Michael and Max Stolba.
2. Map FAISS offsets to rows across files in filename order. Check one known passage, then time one question at k = 50.
3. Run the [same 200 questions](../shared/questions.jsonl) twice. Change only k. Save `predictions_k50.jsonl` and `predictions_k5.jsonl`. Report [exact match](../README.md#score-a-run) and mean seconds per question.
4. Match k = 50 with Max Lindenberger’s predictions by ID. Count answers gained and lost.

Select the multiset index explicitly. We use compression to save RAM and nprobe = 64 from the [index builder](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py). The [paper](https://arxiv.org/pdf/2005.11401#page=4) used HNSW, so retrieved passages may differ.

[DPR paper](https://aclanthology.org/2020.emnlp-main.550/) · [Original Wikipedia passages](https://dl.fbaipublicfiles.com/dpr/wikipedia_split/psgs_w100.tsv.gz)
