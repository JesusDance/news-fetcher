import os

import pytest
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
url = "https://newsapi.org/v2/top-headlines"
url_bbc = f"https://newsapi.org/v2/top-headlines?sources=bbc-news&apiKey={API_KEY}"


@pytest.fixture
def test_response_news(requests_mock):
    requests_mock.get(
        url_bbc,
        json={
            "status": "ok",
            "totalResults": 10,
            "articles": [{"author": "BBC News", "title": "test_title"}],
        },
    )


@pytest.fixture
def test_empty_response(requests_mock):
    requests_mock.get(url_bbc, json={"status": "ok", "totalResults": 0, "articles": []})


@pytest.fixture
def get_no_access(requests_mock):
    requests_mock.get(
        url,
        json={
            "status": "error",
            "code": "apiKeyMissing",
            "message": "Your API key is missing. Append this to the URL with "
            "the apiKey param, or use the x-api-key HTTP header.",
        },
    )
