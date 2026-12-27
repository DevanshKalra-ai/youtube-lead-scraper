import csv
import io

import pytest

import app as webapp


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setitem(webapp._cache, "results", [])
    return webapp.app.test_client()


def test_home_page_loads(client):
    assert client.get("/").status_code == 200


@pytest.mark.parametrize("body", [{}, {"niche": "  "}, {"niche": "x", "count": "abc"}, ["x"]])
def test_bad_input_returns_400(client, body):
    response = client.post("/api/scrape", json=body)
    assert response.status_code == 400
    assert response.get_json()["error"]


@pytest.mark.parametrize("asked, used", [(500, 100), (-3, 1), (None, 20)])
def test_count_is_limited(client, monkeypatch, asked, used):
    seen = []
    monkeypatch.setattr(webapp, "search_youtube", lambda niche, count: seen.append(count) or [])
    assert client.post("/api/scrape", json={"niche": "x", "count": asked}).status_code == 200
    assert seen == [used]


def test_only_with_contact_filter(client, monkeypatch):
    rows = [{"title": "a", "has_contact": True}, {"title": "b", "has_contact": False}]
    monkeypatch.setattr(webapp, "search_youtube", lambda niche, count: rows)
    data = client.post("/api/scrape", json={"niche": "x", "only_with_contact": True}).get_json()
    assert [r["title"] for r in data["results"]] == ["a"]


def test_csv_is_excel_friendly_and_blocks_formulas(client, monkeypatch):
    row = {"title": '=HYPERLINK("http://bad")', "channel": "Café", "views": 5, "phones": ["+15550101234"]}
    monkeypatch.setitem(webapp._cache, "results", [row])
    raw = client.get("/api/export.csv").data
    assert raw.startswith(b"\xef\xbb\xbf")
    exported = next(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    assert exported["title"] == '\'=HYPERLINK("http://bad")'
    assert exported["channel"] == "Café"
    assert exported["phones"] == "'+15550101234"
    assert exported["views"] == "5"
