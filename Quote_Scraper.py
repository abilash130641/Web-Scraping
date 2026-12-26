import requests
from bs4 import BeautifulSoup
import json

URL = "https://quotes.toscrape.com/tag/books/"
SELECTORS = {"card": "div.quote", "quote": "span.text", "author": "small.author"}
AUTHORS = {"Jane Austen", "Mark Twain"}


def extract_quotes(html):
    soup = BeautifulSoup(html, "html.parser")
    quotes = []
    for card in soup.select(SELECTORS["card"]):
        text = card.select_one(SELECTORS["quote"])
        author = card.select_one(SELECTORS["author"])
        if text is None or author is None:
            continue
        if author.get_text(strip=True) in AUTHORS:
            quotes.append({"quote": text.get_text(strip=True).strip("“”"),
                           "author": author.get_text(strip=True)})
    return quotes


def main():
    try:
        response = requests.get(URL, timeout=15,
                                headers={"User-Agent": "StudentQuoteScraper/1.0"})
        response.raise_for_status()
        quotes = extract_quotes(response.text)
        if not quotes:
            print("No matching quotes found. Check the selectors.")
            return
        with open("quotes.json", "w", encoding="utf-8") as file:
            json.dump(quotes, file, indent=4, ensure_ascii=False)
        print(f"Saved {len(quotes)} quotes to quotes.json")
    except (requests.RequestException, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
