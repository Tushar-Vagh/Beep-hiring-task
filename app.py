from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from jobfeed.feed import load, search

ROOT_DIR = Path(__file__).resolve().parent
DATA_PATH = ROOT_DIR / "data" / "jobs.json"

app = FastAPI(title="Job Feed API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def api_root():
    """Health and endpoint discovery route for the backend API."""
    return {"service": "Job Feed API", "endpoints": ["/jobs"]}


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(
        default=None,
        description="Filter by city (case-insensitive; normalizes aliases like Bangalore -> Bengaluru).",
        openapi_examples={
            "pune": {"summary": "Pune (demo)", "value": "Pune"},
            "bangalore": {"summary": "Bangalore -> Bengaluru", "value": "bangalore"},
            "remote": {"summary": "Remote", "value": "Remote"},
            "all": {"summary": "All cities (no filter)", "value": ""},
        },
    ),
    q: Optional[str] = Query(
        default=None,
        description="Case-insensitive keyword filter on job title.",
        openapi_examples={
            "analyst": {"summary": "analyst (demo)", "value": "analyst"},
            "developer": {"summary": "developer", "value": "developer"},
            "intern": {"summary": "intern", "value": "intern"},
            "all": {"summary": "All roles (no filter)", "value": ""},
        },
    ),
    fresher_only: bool = Query(
        default=True,
        description="When true, only include fresher/internship roles (0–1 min years).",
    ),
):
    """Return matching jobs as JSON sorted newest first."""
    jobs = load(DATA_PATH)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
