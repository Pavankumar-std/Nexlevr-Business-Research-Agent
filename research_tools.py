
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


SEARCH_QUERIES = [
    "site:eternal.com Zomato company investor relations business",
    "Zomato food delivery business model customers restaurants India",
    "Eternal Limited annual report Zomato growth business"
]


def search_web(query, max_results=5):
    """Search public sources and remove invalid URLs."""

    try:
        results = DDGS().text(
            query,
            max_results=max_results
        )

        sources = []

        for result in results:
            url = result.get("href", "")

            if not url.startswith(("http://", "https://")):
                continue

            sources.append({
                "title": result.get("title", "No title"),
                "url": url,
                "summary": result.get("body", "No summary"),
                "domain": urlparse(url).netloc
            })

        return sources

    except Exception as error:
        print(f"Search error: {error}")
        return []


def extract_webpage(url):
    """Extract readable text from a public webpage."""

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for element in soup([
            "script", "style", "nav",
            "footer", "header"
        ]):
            element.decompose()

        return soup.get_text(
            separator=" ",
            strip=True
        )[:5000]

    except Exception as error:
        return f"UNVERIFIED: Could not retrieve webpage: {error}"


def collect_company_research(company):
    """Search multiple business research areas."""

    all_sources = []
    seen_urls = set()

    for query in SEARCH_QUERIES:

        print(f"\nSearching: {query}")

        results = search_web(
            f"{company} {query}",
            max_results=5
        )

        for source in results:

            url = source["url"]

            if url not in seen_urls:
                seen_urls.add(url)
                all_sources.append(source)

    return all_sources


if __name__ == "__main__":

    company = "Zomato"

    print("\n================================")
    print(" BUSINESS RESEARCH ENGINE")
    print(" Company:", company)
    print("================================")

    sources = collect_company_research(company)

    print(f"\nTotal unique sources collected: {len(sources)}")

    for index, source in enumerate(sources, start=1):

        print(f"\nSOURCE {index}")
        print("Title:", source["title"])
        print("Domain:", source["domain"])
        print("URL:", source["url"])
        print("Summary:", source["summary"])

    print("\nResearch collection completed.")
