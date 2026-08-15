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

## Deployment (Koyeb)

This repository is configured for free, automated deployment on **Koyeb** using the included `Dockerfile`.

### Setup Instructions

1. Log in to [Koyeb](https://app.koyeb.com/) and click **Create Service**.
2. Select **GitHub** as the deployment method and authorize your repository.
3. Select your `adyuta-ai` repository and the `master` branch.
4. **Builder**: Select **Dockerfile**.
5. **Instance**: Select the **Eco Nano** free tier.
6. **Environment variables**: Open the "Environment variables" section and add the required secrets (see below).
7. **Exposed ports**: Ensure the port is set to `8000` (Path: `/`).
8. Click **Deploy**. Koyeb will automatically build the Docker image and issue a secure HTTPS URL.

### Required Secrets
You must configure the following Environment Variables in the Koyeb dashboard:
* `SECRET_KEY`: A strong 64+ character random string.
* `ALGORITHM`: The JWT signing algorithm (e.g., `HS256`).
* `ACCESS_TOKEN_EXPIRE_MINUTES`: Expiration time for tokens.
* `CORS_ORIGINS`: JSON array of allowed origins (e.g., `["*"]`).

### Database / SQLite Note
By default, the application will run using local SQLite. **However, Koyeb's free tier uses ephemeral file systems**, meaning your local SQLite database will be wiped and reset every time you trigger a new deployment.
If you need persistent data, provision a free external PostgreSQL database (e.g., from Neon.tech or Supabase) and add a `DATABASE_URL` environment variable in Koyeb with your external connection string. The application will automatically detect it and use it instead of SQLite.
