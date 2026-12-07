# job-feed-starter (Backend Track)

A small Python job feed and FastAPI service. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts), normalizes city aliases, deduplicates listings, filters fresher-eligible roles, and supports search via `search()`. `app.py` exposes the feed over HTTP (`GET /jobs`).

## Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the virtual environment:

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

3. Install requirements:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -v
```

## Run the API

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

## Example API Requests

- Default fresher feed (sorted newest first):
  `GET http://127.0.0.1:8000/jobs`
- Filter by city and title substring:
  `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- City alias normalization (`bangalore` -> `Bengaluru`):
  `GET http://127.0.0.1:8000/jobs?city=bangalore`
- Include experienced roles (`fresher_only=false`):
  `GET http://127.0.0.1:8000/jobs?fresher_only=false`
- Health check:
  `GET http://127.0.0.1:8000/health`
