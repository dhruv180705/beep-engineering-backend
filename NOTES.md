# Notes

- **What was broken:** `normalize_city()` looked up `CITY_ALIASES` without lowercasing, `min_years()` picked `nums[-1]` (highest number in ranges like `0-2 yrs`/`1-3 years`), and `dedupe()` compared `(company, title, city)` case-sensitively without normalizing city aliases.
- **What changed:** Lowercased city before alias lookup in `normalize_city()`, updated `min_years()` to return the minimum extracted integer, made `dedupe()` case-insensitive with normalized cities, implemented `search()` in `jobfeed/feed.py`, added FastAPI `GET /jobs` (and `/health`) in `app.py`, and added tests in `tests/test_search.py` and `tests/test_api.py`.
- **What could not be implemented:** The optional Frontend track (static/mobile page and public deployment) was not implemented because this submission completes the Backend track only.
- **Discarded:** Nothing discarded; `data/jobs.json`, `tests/test_feed.py`, and existing function signatures were kept intact.
