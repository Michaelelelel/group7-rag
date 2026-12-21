# Krist Nikolli · Retrieval depth

[Shared setup and sources](../shared/) · Slides 4–5 · Start now

1. Encode 500 passages with DPR. Run RAG-Sequence on all 50 questions with k = 1, 3 and 5. Save one prediction file per k.
2. Report exact match, mean seconds and how often the labeled support ID appears in the top k. Inspect one failure.
3. Once Max L. sends predictions, join by ID. Count answers gained and lost at each k. Only this step waits.

Cite [1–3, 5](../shared/#cite-on-slides). Explain why this curated pool differs from full Wikipedia.
