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

2. Run application locally:
   ```bash
   uvicorn app.main:app --reload
   ```

## Deployment (Render)

This repository is configured for native deployment on Render via the included `render.yaml`. 

### Native Web Service Deployment
Render will automatically detect the Python environment from `requirements.txt`.

* **Build Command**: `pip install -r requirements.txt`
* **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Environment Variables
You must define the following environment variables in the Render dashboard (or they will be read from `render.yaml` automatically):
* `SECRET_KEY`: A strong 64+ character random string.
* `ALGORITHM`: The JWT signing algorithm (e.g. `HS256`).
* `ACCESS_TOKEN_EXPIRE_MINUTES`: Expiration time for tokens.
* `CORS_ORIGINS`: JSON array of allowed origins, e.g., `["https://your-frontend.com"]`.
* `DATABASE_URL`: Connection string for the database.

### Database / SQLite Note
By default, the application uses SQLite. **Render's native file system is ephemeral**, meaning if you deploy without a persistent disk, your local SQLite database will be wiped out on every new deployment. 

To solve this, the included `render.yaml` provisions a **Persistent Disk** mounted to `/data` and sets `DATABASE_URL=sqlite:////data/adyuta.db`. If you prefer a more scalable solution, delete the `disk` block and provision a **Render PostgreSQL** database, then set `DATABASE_URL` to your Postgres connection string.
