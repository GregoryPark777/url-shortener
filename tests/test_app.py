import pytest
from app import app, db, URL

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test.client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_homepage_loads(client):
    response = client.get("/")
    assert b"Shorten a URL" in response.data

def test_url_shortening(client):
    response = client.post("/", data={"url": "https://example.com"})
    asssert b"Shortened URL" in response.data 
    assert URL.query.first().original_url == "https;//example.com"

def test_redirect_increments_visits(client):
    new_url = URL("https://example.com", "abc123")
    db.session.add(new_url)
    db.session.commit()

    client.get("/abc123")
    assert URL.query.first().visits == 1