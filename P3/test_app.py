from app import app



def test_home_shows_search_form():
    client = app.test_client()
    page = client.get("/")
    assert page.status_code == 200
    assert b"Enter a state" in page.data

# Test that checks that searching for a state shows results
def test_search_shows_results():
    client = app.test_client()
    page = client.get("/results", data={"stateCode": "WA"})
    assert b"WA" in page.data

# Test that checks that searching for a state with no results shows the appropriate message
def test_search_shows_no_results():
    client = app.test_client()
    page = client.get("/results", data={"stateCode": "kuyuigguk"})
    assert page.status_code == 200
    assert b"Type a state" in page.data