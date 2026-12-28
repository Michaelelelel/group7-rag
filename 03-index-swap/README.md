# Wikipedia index swap

Michael Hagmann

Can a frozen model track changes in political leadership? The experiment compares answers to identical questions using the [December 2016 DrQA snapshot](https://dl.fbaipublicfiles.com/drqa/docs.db.gz) and the [December 2018 DPR index](../02-rag/). Each year has its own reference answers.

[Lewis et al.](https://arxiv.org/pdf/2005.11401#page=7) studied 82 leadership changes. Our comparison uses a separate question set based on the same idea.

[DrQA data](https://github.com/facebookresearch/DrQA#download-data) · [Passage splitting](https://arxiv.org/pdf/2005.11401#page=4) · [DPR passage encoder](https://huggingface.co/facebook/dpr-ctx_encoder-multiset-base/tree/fdb3d46584386d2f20aa00724ae31cebc348d16b) · [FAISS settings](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py)
