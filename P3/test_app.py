from app import app


def test_home_shows_search_form():
    client = app.test_client()
    page = client.get("/")
    assert page.status_code == 200
    assert b"Enter a state" in page.data

# Test that checks that searching for a state shows results
def test_search_shows_results():
    client = app.test_client()
    page = client.post("/results", data={"state": "WA"})
    assert page.status_code == 200
    assert b"WA" in page.data

# Test that checks that searching for a state with no results shows the appropriate message
def test_search_shows_no_results():
    client = app.test_client()
    page = client.post("/results", data={"state": "1234567890123"})
    assert page.status_code == 200
    assert b"No results found" in page.data