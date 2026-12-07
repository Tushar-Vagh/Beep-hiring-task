# Notes

**What broke:**
- `normalize_city` looked up `CITY_ALIASES` case-sensitively, `min_years` took `nums[-1]` instead of the minimum number (missing `0-2 yrs` and `1-3 years` fresher roles), and `dedupe` was case-sensitive and kept duplicates with `?utm_*` tracking params.

**What changed:**
- Fixed `normalize_city`, `min_years`, and `dedupe` in `jobfeed/feed.py` so all tests pass.
- **Backend:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest first in `jobfeed/feed.py` and exposed `GET /jobs` via FastAPI in `app.py`.
- **Frontend:** Built a mobile-first responsive page in `frontend/index.html` showing the fresher feed with city filter, search box, filters, and configurable `GET /jobs` integration.
