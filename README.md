# 4Mation Skins Routine Finder

A skincare product recommendation prototype built for 4Mation Skins. The app collects a customer's skin profile, recommends a suitable product routine, and presents matching 4Mation products with direct product links and a polished customer-facing interface.

## Preview

The prototype includes:

- A Streamlit website-style frontend with an aesthetic skincare UI
- FastAPI backend endpoints for recommendations and product data
- SQLite product database seeded from `data/products.csv`
- Chroma vector search for product retrieval
- Optional OpenAI-powered embeddings and explanations
- Local fallback logic so the app can run without an API key
- Swagger API docs for backend testing

## Tech Stack

- Frontend: Streamlit
- Backend API: FastAPI
- Database: SQLite
- Vector Store: ChromaDB
- Data Source: CSV product catalog
- Optional AI: OpenAI embeddings and chat model

## Project Structure

```text
.
├── app.py                  # Streamlit frontend
├── backend/
│   ├── main.py             # FastAPI routes
│   ├── db.py               # SQLite setup and product loading
│   ├── rag.py              # Recommendation logic
│   ├── vector_store.py     # Chroma indexing and retrieval
│   ├── embeddings.py       # OpenAI or local fallback embeddings
│   ├── models.py           # Request/response schemas
│   └── settings.py         # Environment settings
├── data/
│   └── products.csv        # Product catalog
├── assets/
│   └── products/           # Local product images
├── requirements.txt
└── .env.example
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Optional: create a `.env` file if you want OpenAI-powered embeddings and explanation generation:

```bash
cp .env.example .env
```

Then add your API key inside `.env`:

```text
OPENAI_API_KEY=your_api_key_here
```

The app also runs without an API key using local fallback embeddings and fallback explanations.

## Run The Backend

Start the FastAPI service in Terminal 1:

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API docs:

```text
http://127.0.0.1:8000/docs
```

Useful endpoints:

- `GET /health`
- `GET /products`
- `POST /recommend`
- `POST /reindex`

## Run The Streamlit App

Open a second terminal, activate the same virtual environment, then run:

```bash
streamlit run app.py
```

Streamlit will open the prototype in your browser, usually at:

```text
http://localhost:8501
```

If the browser does not open automatically, copy the local URL shown in the terminal and paste it into your browser.

## How It Works

1. The customer selects skin type, primary concern, age range, and routine preference.
2. The frontend sends this profile to the FastAPI backend.
3. The backend loads product data from SQLite and product context from Chroma.
4. Recommendation logic ranks products using concern, skin type, age group, and semantic similarity.
5. The app returns a routine category, product matches, AM/PM steps, reasoning, and product links.
6. Streamlit displays the result as a customer-friendly skincare routine.

## Notes

This is a prototype designed to demonstrate product discovery, recommendation logic, backend API design, and frontend presentation. Product mappings and skincare guidance should be reviewed by the 4Mation team before production use.
