import os
from pathlib import Path

from dotenv import load_dotenv

from app.files import JsonHandle
from app.news_class import NewsClient

PATH = Path("news.json")
load_dotenv()
API_KEY = os.getenv("API_KEY")


if __name__ == "__main__":
    while True:
        type_news = input("Select type of news, for example BBC: ").lower()
        if type_news == 'bbc':
            break

    news = NewsClient(type_news, API_KEY)
    news = news.get_news('https://newsapi.org/v2/top-headlines?sources=bbc-news')
    if news is not None:
        json_file = JsonHandle(news, PATH)
        json_file.save()
        json_file.load()


