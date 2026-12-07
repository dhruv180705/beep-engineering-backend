from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import is_fresher

client = TestClient(app)


def test_health_endpoint():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_get_jobs_default_returns_sorted_fresher_feed():
    resp = client.get("/jobs")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(is_fresher(job) for job in data)
    dates = [job["posted_on"] for job in data]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_filters_by_city_alias_and_query():
    resp = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) > 0
    for job in data:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()
        assert is_fresher(job)


def test_get_jobs_city_alias_normalization():
    resp = client.get("/jobs", params={"city": "bangalore"})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) > 0
    assert all(job["city"] == "Bengaluru" for job in data)


def test_get_jobs_fresher_only_false_includes_senior_experience():
    resp = client.get("/jobs", params={"fresher_only": "false"})
    assert resp.status_code == 200
    all_jobs = resp.json()
    fresher_jobs = client.get("/jobs", params={"fresher_only": "true"}).json()
    assert len(all_jobs) > len(fresher_jobs)
    assert any(not is_fresher(job) for job in all_jobs)


def test_get_jobs_no_match_returns_empty_list():
    resp = client.get("/jobs", params={"city": "Atlantis"})
    assert resp.status_code == 200
    assert resp.json() == []


def test_get_jobs_invalid_fresher_only_returns_422():
    resp = client.get("/jobs", params={"fresher_only": "not-a-bool"})
    assert resp.status_code == 422
