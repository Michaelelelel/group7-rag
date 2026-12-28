# Wikipedia retrieval

Krist Nikolli

This experiment compares the [question-only baseline](../01-baseline/) with RAG using 5 or 50 Wikipedia passages. Five is the [checkpoint default](https://huggingface.co/facebook/rag-sequence-nq/blob/c0d9c6ceda8a69c78091abb7aa734a97b75b89fd/config.json). The [paper’s QA evaluation](https://arxiv.org/pdf/2005.11401#page=17) used 50 with greedy generation and [thorough decoding](https://arxiv.org/pdf/2005.11401#page=4).

The 2018 [DPR corpus](https://dl.fbaipublicfiles.com/dpr/wikipedia_split/psgs_w100.tsv.gz) is stored in [157 passage files](https://huggingface.co/datasets/facebook/wiki_dpr/tree/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/data/psgs_w100/multiset). Our [compressed FAISS index](https://huggingface.co/datasets/facebook/wiki_dpr/resolve/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/index/psgs_w100.multiset.IVF4096_HNSW128_PQ128-IP-train.faiss) reduces memory use and may return different passages from the paper’s HNSW index.

[DPR paper](https://aclanthology.org/2020.emnlp-main.550/) · [Index construction](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py)
