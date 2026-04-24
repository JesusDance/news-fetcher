import os

from dotenv import load_dotenv

from app.files import JsonHandle
from app.news_class import NewsClient

load_dotenv()
API_KEY = os.getenv("API_KEY")
url = "https://newsapi.org/v2/top-headlines?sources=bbc-news"


def test_get_news(test_response_news):
    response = NewsClient("bbc", API_KEY)
    news = response.get_news(url)

    assert news["status"] == "ok"
    assert news["articles"][0]["author"] == "BBC News"


def test_json_file_create(tmp_path, test_response_news):
    response = NewsClient("bbc", API_KEY)
    news = response.get_news(url)
    test_file = tmp_path / "test_news.json"

    file = JsonHandle(news, test_file)
    file.save()
    file.load()

    assert test_file.exists()
    assert news["status"] == "ok"
    assert isinstance(news["articles"], list)
    assert len(news["articles"]) > 0


def test_empty_news(tmp_path, test_empty_response):
    response = NewsClient("bbc", API_KEY)
    news = response.get_news(url)
    test_file = tmp_path / "test_news.json"

    file = JsonHandle(news, test_file)
    file.save()
    file.load()

    assert news["status"] == "ok"
    assert len(news["articles"]) == 0


def test_key_missing(tmp_path, get_no_access):
    response = NewsClient("bbc", API_KEY)
    news = response.get_news(url)
    test_file = tmp_path / "test_news.json"

    file = JsonHandle(news, test_file)
    file.save()
    file.load()

    assert news["status"] == "error"
