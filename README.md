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

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Nithin2005-design/adyuta-ai.git
   cd adyuta-ai
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure `.env`**:
   Create a `.env` file in the root directory and add the following:
   ```env
   SECRET_KEY=your_secure_random_string_here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   CORS_ORIGINS=["*"]
   DATABASE_URL=sqlite:///./adyuta.db
   ```

5. **Run the API locally**:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access Documentation**:
   Once running, you can interact with the API through the auto-generated Swagger UI at:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

7. **Run tests**:
   ```bash
   python -m pytest tests/
   ```

## Deployment (Hugging Face Spaces)

This repository is configured for free deployment on **Hugging Face Spaces** using a Docker Space.

### Setup Instructions

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces) and click **Create new Space**.
2. Set a Space name and choose **Docker** as the Space SDK.
3. Choose **Blank** as the Docker template.
4. Clone your new Hugging Face Space repository locally, or push this existing codebase directly to the Space's Git remote.
5. In the Hugging Face Space **Settings**, scroll down to **Variables and secrets**.

### Required Secrets
You must add the following **New Secret** values in the Hugging Face dashboard (these are excluded from the Docker image for security):
* `SECRET_KEY`: A strong 64+ character random string.
* `ALGORITHM`: The JWT signing algorithm (e.g., `HS256`).
* `ACCESS_TOKEN_EXPIRE_MINUTES`: Expiration time for tokens.
* `CORS_ORIGINS`: JSON array of allowed origins (e.g., `["*"]`).

### Database / SQLite Note
By default, the application uses local SQLite. **Hugging Face Spaces have ephemeral storage**, meaning your local SQLite database (`adyuta.db`) will be reset every time the Space restarts or goes to sleep.
If you need persistent data, provision a free external database (like Supabase, Neon, or Render PostgreSQL) and add a `DATABASE_URL` secret in your Hugging Face Space settings with the external connection string.
