# Max Stolba · Adaptive retrieval · Slides 8–9

- Use Krist’s [Wikipedia index and settings](../shared/models.json) for all 200 questions.
- Compare one search with an optional second search. After five hits, `Qwen/Qwen2.5-7B-Instruct` chooses STOP or rewrites the query.
- BART answers the original question using the final five hits. Report normalized exact match, mean searches and mean seconds per question.
