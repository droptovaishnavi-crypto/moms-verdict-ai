# Moms Verdict AI (EN + AR)

## 🚀 Overview
Moms Verdict AI is a backend AI prototype that transforms raw product reviews into structured, decision-friendly insights for moms.

It converts unstructured reviews into:
- Summary (English & Arabic)
- Pros & Cons
- Sentiment (Positive / Neutral / Negative)
- Confidence score

---

## 💡 Problem Statement
On e-commerce platforms like Mumzworld, customers often struggle to make decisions due to large volumes of scattered and unstructured reviews.

This project solves that by generating a clear and concise “Moms Verdict” — helping users quickly understand whether a product is worth buying.

---

## 🧠 What is “Moms Verdict”?
“Moms Verdict” is a structured output that summarizes multiple reviews into a single, easy-to-understand decision layer.

It includes:
- A short summary
- Key advantages (pros)
- Key concerns (cons)
- Overall sentiment
- Confidence score
- Multilingual output (English & Arabic)

---

## 🛠️ Approach
The system follows a simple pipeline:

Reviews (JSON) → Processing → Structured Output

Key steps:
- Aggregate product reviews
- Analyze ratings to determine sentiment
- Extract key pros and cons
- Generate bilingual summaries (EN + AR)
- Return structured JSON output

---

## ✨ Features
- Multilingual output (English + Arabic)
- Structured JSON responses
- Sentiment analysis
- Confidence scoring
- Edge case handling (low review data)
- Evaluation-ready design

---

## 📂 Project Structure

moms-verdict-ai/
│
├── app/
│   ├── main.py
│   ├── summarizer.py
│   └── evaluator.py
│
├── data/
│   └── reviews.json
│
├── outputs/
│   └── sample_outputs.json
│
├── README.md
├── EVALS.md
├── TRADEOFFS.md
├── requirements.txt

---

## ▶️ How to Run

### 1. Clone the repository
git clone https://github.com/droptovaishnavi-crypto/moms-verdict-ai.git  
cd moms-verdict-ai  

### 2. Create virtual environment
python -m venv venv  
venv\Scripts\activate  

### 3. Install dependencies
pip install -r requirements.txt  

### 4. Run the project
python app/main.py  

---

## 📊 Sample Output

📦 Product: Baby Stroller
{
  "summary_en": "This product has positive feedback from moms...",
  "summary_ar": "هذا المنتج لديه آراء متنوعة...",
  "pros": ["Very lightweight and easy to fold"],
  "cons": ["Some minor usability concerns reported"],
  "sentiment": "Positive",
  "confidence": 0.78
}

---

## 🧪 Evaluation
Basic evaluation scenarios:
- Positive reviews
- Mixed reviews
- Negative reviews
- Low data cases

The system ensures consistent structured outputs and handles edge cases effectively.

---

## ⚖️ Tradeoffs

### Design Choices
- Used rule-based logic to ensure reliability and avoid API dependency
- Designed structured JSON output for consistency

### Limitations
- Does not use real-time LLM intelligence
- Limited dataset size

### Future Improvements
- Integrate LLM APIs for advanced reasoning and summarization
- Improve Arabic fluency and naturalness
- Scale with real-world customer data

---

## 🔐 API & Security Note
No API keys are included in this repository for security reasons.  
The system is designed to support API integration without exposing sensitive credentials.
---

## 📌 Submission Details
Track: AI Engineering (Track A)

---

## 👩‍💻 Author
Vaishnavi
