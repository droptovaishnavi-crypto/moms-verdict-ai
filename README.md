# Moms Verdict AI (EN + AR)

## Summary
This project builds an AI system that converts raw product reviews into structured “Moms Verdict” insights in English and Arabic.

It extracts:
- Pros & Cons
- Sentiment
- Confidence score

## Features
- Multilingual (English + Arabic)
- Structured JSON output
- Edge case handling
- Evaluation-ready pipeline

## How to Run

```bash
python app/main.py


---

# 📊 3. Create EVALS.md

```md
# Evaluation

## Test Cases
- Positive reviews
- Mixed sentiment
- Negative reviews
- Empty reviews

## Results
- Majority outputs are structured correctly
- Handles edge cases like missing reviews

## Limitations
- Rule-based logic (no live LLM)
