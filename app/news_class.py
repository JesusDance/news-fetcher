import requests


class NewsClient:
    def __init__(self, type_news: str, api_key: str) -> None:
        self.type_news = type_news
        self.api_key = api_key


    def get_news(self, url: str):
        full_url = url + f"&apiKey={self.api_key}"
        try:
            response = requests.get(full_url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"HTTP error: {e}")
