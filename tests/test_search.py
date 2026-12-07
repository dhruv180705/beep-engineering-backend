from jobfeed.feed import fresher_feed, load, search


SAMPLE_JOBS = [
    {
        "id": "1",
        "title": "Data Analyst",
        "company": "Acme Labs",
        "city": "bangalore",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://jobs.example.com/1",
    },
    {
        "id": "2",
        "title": "DATA ANALYST",
        "company": "Acme Labs",
        "city": "Bengaluru",
        "experience": "0-2 yrs",
        "posted_on": "2026-11-10",
        "url": "https://jobs.example.com/1?utm_source=feed",
    },
    {
        "id": "3",
        "title": "Senior Backend Engineer",
        "company": "Quanta AI",
        "city": "bangalore",
        "experience": "3-5 years",
        "posted_on": "2026-11-25",
        "url": "https://jobs.example.com/3",
    },
    {
        "id": "4",
        "title": "Business Analyst",
        "company": "Orbit Retail",
        "city": "PUNE",
        "experience": "1-3 years",
        "posted_on": "2026-11-20",
        "url": "https://jobs.example.com/4",
    },
    {
        "id": "5",
        "title": "Frontend Developer",
        "company": "Kite Finance",
        "city": "delhi",
        "experience": "Fresher",
        "posted_on": "2026-11-28",
        "url": "https://jobs.example.com/5",
    },
]


def test_search_defaults_fresher_only_deduped_normalized_and_sorted():
    results = search(SAMPLE_JOBS)
    assert [r["id"] for r in results] == ["5", "4", "1"]
    assert [r["city"] for r in results] == ["New Delhi", "Pune", "Bengaluru"]
    # Original input should not be mutated
    assert SAMPLE_JOBS[0]["city"] == "bangalore"


def test_search_filters_by_city_alias_case_insensitively():
    results = search(SAMPLE_JOBS, city="Bangalore")
    assert len(results) == 1
    assert results[0]["id"] == "1"
    assert results[0]["city"] == "Bengaluru"


def test_search_filters_by_role_contains_case_insensitively():
    results = search(SAMPLE_JOBS, role_contains="ANALYST")
    assert [r["id"] for r in results] == ["4", "1"]


def test_search_fresher_only_false_includes_experienced_roles():
    results = search(SAMPLE_JOBS, city="bangalore", fresher_only=False)
    assert [r["id"] for r in results] == ["3", "1"]


def test_search_empty_filters_and_no_matches():
    assert search(SAMPLE_JOBS, city="  ", role_contains="") == search(SAMPLE_JOBS)
    assert search(SAMPLE_JOBS, city="Chennai") == []


def test_search_compatible_with_loaded_dataset_and_fresher_feed():
    jobs = load("data/jobs.json")
    feed_results = fresher_feed(jobs)
    search_results = search(jobs)
    assert len(search_results) == len(feed_results)
    dates = [r["posted_on"] for r in search_results]
    assert dates == sorted(dates, reverse=True)
