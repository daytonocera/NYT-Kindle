from dotenv import load_dotenv
import os
import requests
from newspaper import Article



if __name__ == "__main__":
    load_dotenv()

    NYT_KEY = os.getenv("NYT_KEY")

    uri = "https://api.nytimes.com/svc/topstories/v2/home.json"
    params = {"api-key": NYT_KEY}

    response = requests.get(uri, params)
    response.raise_for_status()

    data = response.json()
    for result in data["results"]:
        url = result["url"]

        article = Article(url)
        article.download()
        article.parse()

        print("Title:", article.title)
        print("Authors:", article.authors)
        print("Publish Date:", article.publish_date)
        print("Text preview:\n", article.text[:500])
        print()
        print()
