import sys
import re
import requests
import asyncio
from crawl import get_domain, normalize_url, extract_page_data
from async_crawler import crawl_site_async

URL_REGEX = re.compile(
    r"^https?://"  # http:// or https://
    r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,63}\.?|"  # Domain name (e.g., example.com)
    r"localhost|"  # localhost
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # OR IPv4 address
    r"(?::\d+)?"  # Optional port (e.g., :8080)
    r"(?:/?|[/?]\S+)$",  # Optional path, query, or fragment
    re.IGNORECASE,
)

def url_is_valid(url):
    return URL_REGEX.match(url)

def get_html(url):
    if not url_is_valid(url):
        raise Exception(f"Invalid URL: '{url}'.")
        
    response = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"})

    if response.status_code >= 400:
        raise Exception(f"there was an error fetching '{url}'. error code: {response.status_code}")
    if not "text/html" in response.headers["content-type"]:
        raise Exception(f"error fetching '{url}'. expected content-type 'text/html', but got '{response.headers["content-type"]}'")
    return response.content

def crawl_page(base_url, current_url=None, page_data=None):
    current_url_normalized = normalize_url(current_url)
    print(f"Crawling on page: {current_url_normalized}")

    if get_domain(base_url) != get_domain(current_url):
        print(f"Reached a link to an external website {current_url}. Returning.")
        return
    if current_url_normalized in page_data:
        print(f"URL {current_url} has already been checked. Returning.")
        return
    
    current_url_data = extract_page_data(get_html(current_url_normalized), base_url)
    print(f"Got {len(current_url_data["outgoing_links"])} links.")
    page_data[current_url_normalized] = current_url_data
    for url in current_url_data["outgoing_links"]:
        crawl_page(base_url, url, page_data)

def print_scraped_data(scraped_data):
    print(f"\n----------------| Finished Scraping! |----------------\n")
    print(f"\nGot {len(scraped_data)} URLs:\n")
    for url in scraped_data:
        print(f"\t[{url}]")

async def main() -> None:
    if len(sys.argv) < 4:
        print("not enough arguments provided")
        sys.exit(1)
    elif len(sys.argv) > 4:
        print("too many arguments provided")
        sys.exit(1)

    BASE_URL = sys.argv[1]
    MAX_CONCURRENCY = sys.argv[2]
    MAX_PAGES = sys.argv[3]
    print(f"starting crawl of: {BASE_URL}")
    finished_crawler = await crawl_site_async(BASE_URL, MAX_CONCURRENCY, MAX_PAGES)
    print_scraped_data(finished_crawler.page_data)

if __name__ == "__main__":
    asyncio.run(main())