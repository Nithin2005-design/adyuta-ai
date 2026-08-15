# Adyuta AI

AI-powered prediction and embedding service.

## Project Structure

```
adyuta-ai/
│
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── health.py
│   │   │   ├── prediction.py
│   │   │   └── embedding.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── logger.py
│   │   └── utils.py
│   │
│   ├── services/
│   │   ├── predictor.py
│   │   ├── embeddings.py
│   │   └── preprocessing.py
│   │
│   ├── schemas/
│   │   ├── request.py
│   │   └── response.py
│   │
│   ├── main.py
│   └── __init__.py
│
├── models/
│   ├── symptom_model.pkl
│   └── tokenizer/
│
├── data/
├── notebooks/
├── tests/
├── docs/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run application:
   ```bash
   uvicorn app.main:app --reload
   ```
