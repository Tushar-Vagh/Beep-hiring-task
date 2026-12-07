# Fresher Job Feed

A job discovery platform built with Python/FastAPI and a standalone responsive frontend. `jobfeed/feed.py` cleans and deduplicates `data/jobs.json` (325 posts -> 164 fresher roles), `app.py` serves the `GET /jobs` API, and `frontend/index.html` provides the mobile-first UI.

## Live Links

- **Frontend (GitHub Pages):** https://tushar-vagh.github.io/Beep-hiring-task/
- **Backend API (Vercel):** https://jobsearch-backend-sigma.vercel.app
- **API Docs (Swagger UI):** https://jobsearch-backend-sigma.vercel.app/docs

> **Running locally?** By default, `frontend/index.html` (around line `2066`, `DEFAULT_API_BASE_URL`) points to the deployed backend URL (`https://jobsearch-backend-sigma.vercel.app`). To connect the frontend to your local backend instead, replace that line with:
> ```js
> const DEFAULT_API_BASE_URL = "http://127.0.0.1:8000";
> ```
> *(Or keep the code unchanged and open `http://127.0.0.1:5500/?api=http://127.0.0.1:8000`.)*

## Project Structure

```text
├── app.py                              # FastAPI backend (GET /, GET /jobs) with CORS
├── jobfeed/
│   └── feed.py                         # Cleaning, dedupe, fresher filter, and search()
├── data/
│   └── jobs.json                       # 325 fictional job listings
├── frontend/
│   └── index.html                      # Standalone responsive UI (mobile-first)
├── tests/
│   ├── test_feed.py                    # Core feed unit tests
│   └── test_search_api.py              # Search, CORS, and API integration tests
├── .github/workflows/deploy-frontend.yml
├── vercel.json                         # Bundles data/jobs.json for Vercel Python runtime
├── .vercelignore                       # Excludes frontend/ and tests/ from backend deploy
├── requirements.txt                    # Backend runtime dependencies (fastapi, uvicorn)
├── ISSUE.md
└── NOTES.md
```

## Prerequisites

- Python 3.11+ (with `pip`)
- Optional: Node.js (`npx vercel`) for Vercel CLI deployments

## Installation

Install backend dependencies and test dependencies:

```powershell
pip install -r requirements.txt
pip install pytest httpx
```

*(If your machine has multiple Python versions, use your Python 3.11 executable explicitly, e.g. `py -3.11 -m pip install ...` or `C:\Users\trvag\AppData\Local\Programs\Python\Python311\python.exe -m pip install ...`.)*

## Running Tests

Run all unit and API tests without changing `tests/test_feed.py`:

```powershell
python -m pytest -v
```

If running bare `pytest` on Windows PowerShell, add the project root to `PYTHONPATH` first:

```powershell
$env:PYTHONPATH="."; pytest -v
```

*(On bash/macOS/Linux: `PYTHONPATH=. pytest -v`.)*

## Running Locally

Backend and frontend are decoupled so they run on separate origins (with CORS enabled on the backend):

### 1. Start the Backend (Port 8000)

```powershell
python -m uvicorn app:app --reload --port 8000
```

- Health/root: `http://127.0.0.1:8000/`
- Filtered search: `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- Swagger UI: `http://127.0.0.1:8000/docs`

### 2. Start the Frontend (Port 5500)

```powershell
python -m http.server 5500 --directory frontend
```

- Open `http://127.0.0.1:5500/` to use the configured production backend (`DEFAULT_API_BASE_URL` in `frontend/index.html`).
- Open `http://127.0.0.1:5500/?api=http://127.0.0.1:8000` to point the frontend at your local backend server without editing code.

## API Reference

### `GET /jobs`

Returns matching jobs as a JSON array sorted newest first (`posted_on` descending).

| Query Parameter | Type | Default | Description |
|---|---|---|---|
| `city` | `string \| null` | `null` | Case-insensitive city filter; normalizes aliases (`Bangalore` -> `Bengaluru`, `Gurgaon` -> `Gurugram`, `Delhi` -> `New Delhi`, `Navi Mumbai` -> `Mumbai`). |
| `q` | `string \| null` | `null` | Case-insensitive keyword search on job title. |
| `fresher_only` | `boolean` | `true` | When `true`, returns only jobs accepting `0` or `1` minimum years (`Fresher`, `Internship`, `0-2 yrs`, `1-3 years`, etc.). |

Example requests:

```powershell
Invoke-RestMethod "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
Invoke-RestMethod "http://127.0.0.1:8000/jobs?city=bangalore"
Invoke-RestMethod "http://127.0.0.1:8000/jobs?city=Pune&q=analyst&fresher_only=false"
```

## Deployment

### Backend -> Vercel

From the project root (uses `vercel.json` and `.vercelignore`):

```powershell
npx vercel --prod
```

If you change the backend URL, update `DEFAULT_API_BASE_URL` in `frontend/index.html`.

### Frontend -> GitHub Pages

Pushes to `main` automatically deploy `./frontend` via `.github/workflows/deploy-frontend.yml` (with **Settings -> Pages -> Source** set to **GitHub Actions**).

```powershell
git add .
git commit -m "Update project"
git push origin main
```

*(Alternatively, deploy the frontend separately to Vercel via `cd frontend` then `npx vercel --prod`.)*
