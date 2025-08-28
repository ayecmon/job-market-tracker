import requests
from urllib.parse import quote
import os

API_TOKEN = os.getenv(APIFY_API_TOKEN)

if not API_TOKEN:
    raise ValueError("API token env variable is not set.")

ACTOR_ID = "memo23/apify-hiring-cafe-scraper"

def fetch_hiringcafe_jobs(keywords: str, max_items: int = 50):

    encoded_url = quote(keywords)
    search_url = (
        f"https://hiring.cafe/?searchState=%7B%22keywords%22%3A%22{encoded_url}%22"
        f"%2C%22sortBy%22%3A%22date%22%7D"
    )

    payload = {
        "startUrls" : [{"url": search_url}],
        "maxItems" :max_items
    }

    #sends post request to the Apify API
    resp = requests.post(
        f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset?token={API_TOKEN}",
        json = {"input": payload},
        timeout = 60
    )

    resp.raise_for_status()
    return resp.json().get("items", [])