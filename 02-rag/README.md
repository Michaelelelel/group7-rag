# Krist Nikolli · Wikipedia retrieval · Slides 4–5

- Share the [compressed FAISS index and 157 passage files](../shared/sources.json) with Max Stolba. Map FAISS row offsets to Parquet rows in filename order.
- Run RAG-Sequence on all 200 questions with k = 5. Report normalized exact match.
- Join Max Lindenberger’s predictions by ID. Count incorrect→correct and correct→incorrect answers.
