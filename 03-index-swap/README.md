# Michael Hagmann · Slides 6–7

Does the answer change when we swap Wikipedia snapshots?

1. Find offices where the holder changed between December 2016 and December 2018. Write “Who is {position}?” once per office. Record both answers and dated sources before testing.
2. Use the [2018 index](../02-rag/). The [2016 DrQA dump](https://github.com/facebookresearch/DrQA) still needs a compatible index. Verify availability first. If building it, match the 2018 passage splitting, [DPR encoder](https://huggingface.co/facebook/dpr-ctx_encoder-multiset-base/tree/fdb3d46584386d2f20aa00724ae31cebc348d16b) and search settings.
3. Ask the same questions on both indexes. Keep the [model and decoding](../README.md#shared-settings) fixed. We use 50 passages as in the main QA run.
4. Report accuracy against each year’s answers for both runs. Count how often both answers are correct for their respective years.

The [paper’s index swap](https://arxiv.org/pdf/2005.11401#page=7) covered 82 leadership changes. Our questions are separate from Natural Questions.
