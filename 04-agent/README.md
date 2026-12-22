# Max Stolba · Adaptive retrieval

[Shared setup and sources](../shared/) · Slides 8–9 · Start now

1. Run fixed RAG-Sequence with k = 3 on the shared 50 questions and 500 passages.
2. Repeat with `Qwen/Qwen2.5-7B-Instruct` choosing STOP or one rewritten search after seeing the first hits. Search the same index. BART answers the original question from the last three hits. Log the decision, query, evidence IDs and total time.
3. Compare exact match, paired gains/losses, search count and time. Show one trace. Keep live web access for discussion so source access stays constant.

Cite [1–3, 5–6](../shared/#cite-on-slides). Update slide 8 to match the local test. Only the conclusion waits for everyone’s findings.
