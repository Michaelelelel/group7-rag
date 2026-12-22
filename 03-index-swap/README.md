# Michael Hagmann · Index swap · Slides 6–7

- Select ten changed facts. Save each question, both dated passages, source URLs and accepted answers.
- Encode titles and texts with `facebook/dpr-ctx_encoder-multiset-base`. Build three small indexes with identical distractors.

| Index | Evidence | Expected answer |
|---|---|---|
| A | Old | Old |
| B | Updated | New |
| C | Both | New |

- Run each question against A, B and C with [RAG-Sequence](../shared/models.json) and k = 2.
- Report correct A→B switches out of ten. For C, count cases with both versions retrieved and the fraction of those yielding the newer answer.
