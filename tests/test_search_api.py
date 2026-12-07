from pathlib import Path

from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import search


SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "PUNE",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1",
    },
    {
        "id": "2",
        "title": "Business Analyst",
        "company": "Beta Corp",
        "city": "pune",
        "experience": "1-3 years",
        "posted_on": "2026-11-20",
        "url": "https://x/2",
    },
    {
        "id": "3",
        "title": "Senior Data Analyst",
        "company": "Gamma Inc",
        "city": "Pune",
        "experience": "3-5 years",
        "posted_on": "2026-11-25",
        "url": "https://x/3",
    },
    {
        "id": "4",
        "title": "Frontend Developer",
        "company": "Quanta AI",
        "city": "bangalore",
        "experience": "Fresher",
        "posted_on": "2026-11-18",
        "url": "https://x/4",
    },
    {
        "id": "5",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "Pune",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://x/1?utm_source=feed",
    },
]


def test_search_filters_city_role_fresher_and_sorts_newest_first():
    res = search(SAMPLE_JOBS, city="pune", role_contains="analyst")
    assert [j["id"] for j in res] == ["2", "1"]
    assert all(j["city"] == "Pune" for j in res)


def test_search_city_alias_matching():
    res = search(SAMPLE_JOBS, city="Bengaluru")
    assert [j["id"] for j in res] == ["4"]
    assert res[0]["city"] == "Bengaluru"


def test_search_fresher_only_false_includes_experienced():
    res = search(SAMPLE_JOBS, city="Pune", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["3", "2", "1"]


def test_get_jobs_endpoint_filters_and_sorts():
    client = TestClient(app)
    resp = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) > 0
    assert all(j["city"] == "Pune" for j in data)
    assert all("analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_endpoint_fresher_only_toggle():
    client = TestClient(app)
    fresher = client.get("/jobs", params={"city": "Pune", "q": "analyst"}).json()
    all_jobs = client.get(
        "/jobs", params={"city": "Pune", "q": "analyst", "fresher_only": "false"}
    ).json()
    assert len(all_jobs) >= len(fresher)


def test_backend_cors_and_separated_frontend():
    client = TestClient(app)
    root = client.get("/")
    assert root.status_code == 200
    assert root.json()["endpoints"] == ["/jobs"]

    cors_resp = client.get(
        "/jobs",
        headers={"Origin": "https://frontend-example.vercel.app"},
    )
    assert cors_resp.status_code == 200
    assert cors_resp.headers.get("access-control-allow-origin") == "*"

    frontend_html = (Path(__file__).resolve().parent.parent / "frontend" / "index.html").read_text(
        encoding="utf-8"
    )
    assert "Fresher Job Feed" in frontend_html
    assert "Your Career" in frontend_html
    assert "Search Jobs" in frontend_html
    assert "DEFAULT_API_BASE_URL" in frontend_html
    assert 'id="apply-btn"' in frontend_html

