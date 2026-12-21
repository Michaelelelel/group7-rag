# Michael Hagmann · Changing evidence

[Shared setup and sources](../shared/) · Slides 6–7 · Start now

1. Choose ten documented changes before testing. For each, save one fixed question, old and new accepted answers, two parallel dated passages, source URLs and publication dates. Ask for the latest fact in the supplied records. Check the background for conflicting evidence.
2. Keep DPR, RAG-Sequence, k = 2 and the same 500 background passages fixed. Re-encode changed passages.

| Index | Added evidence | Expected answer |
|---|---|---|
| A · 510 passages | Ten old records | Old |
| B · 510 passages | Ten replacements | New |
| C · 520 passages | Both sets | New |

3. Count correct A→B switches out of ten. For C report both versions retrieved out of ten, then newer answer chosen among those cases. Show one trace. RAG scores each passage separately.

Cite [3, §4.5](../shared/#cite-on-slides) and the dated sources. These ten questions measure updates separately from QA accuracy. Exclude fictional pilots.
