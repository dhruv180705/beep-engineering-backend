from pathlib import Path

from fastapi import FastAPI, HTTPException, Query

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

app = FastAPI(title="Job Feed API", version="1.0.0")


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city name or alias"),
    q: str | None = Query(default=None, description="Case-insensitive substring match on job title"),
    fresher_only: bool = Query(default=True, description="Return only fresher-eligible jobs"),
):
    """Return deduplicated, city-normalized jobs sorted newest first."""
    try:
        jobs = load(DATA_PATH)
    except (OSError, ValueError) as exc:
        raise HTTPException(status_code=500, detail="Failed to load job listings.") from exc
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
