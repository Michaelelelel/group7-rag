# Michael Hagmann · Index swap

1. Find offices where the holder changed between December 2016 and December 2018. Write “Who is {position}?” once per office. Record both answers and dated sources before testing.
2. Use the [2018 index](../02-rag/). Download the [2016 DrQA database](https://dl.fbaipublicfiles.com/drqa/docs.db.gz) ([source](https://github.com/facebookresearch/DrQA#download-data)). Split articles into [non-overlapping 100-word passages](https://arxiv.org/pdf/2005.11401#page=4). Match the 2018 [DPR encoder](https://huggingface.co/facebook/dpr-ctx_encoder-multiset-base/tree/fdb3d46584386d2f20aa00724ae31cebc348d16b) and [FAISS settings](https://huggingface.co/datasets/facebook/wiki_dpr/blob/0ae2454140a2d6864475c83f26e6dc9cd4ab9ce4/wiki_dpr.py).
   Encode titles and passages in batches. Fit FAISS compression on a sample, then add all vectors in order. Save each passage under its zero-based FAISS row number.
3. Use [shared/rag.py](../shared/rag.py) with `load_index(index_path, passage_files)` for 2016 and `load_wiki()` for 2018. Store 2016 titles and texts in Parquet columns `title` and `text`, in index order across sorted filenames. Ask the same questions on both indexes. Keep the [model and decoding](../README.md#shared-settings) fixed.
4. Report accuracy against each year’s answers for both runs. Count how often both answers are correct for their respective years.

The [paper’s index swap](https://arxiv.org/pdf/2005.11401#page=7) covered 82 leadership changes.
