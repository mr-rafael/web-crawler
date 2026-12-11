from crawl import get_domain
import asyncio
import aiohttp
import re
import requests
from crawl import normalize_url, extract_page_data

def url_is_valid(url):
    URL_REGEX = re.compile(
        r"^https?://"  # http:// or https://
        r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,63}\.?|"  # Domain name (e.g., example.com)
        r"localhost|"  # localhost
        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # OR IPv4 address
        r"(?::\d+)?"  # Optional port (e.g., :8080)
        r"(?:/?|[/?]\S+)$",  # Optional path, query, or fragment
        re.IGNORECASE,
    )
    return URL_REGEX.match(url)

class AsyncCrawler:
    def __init__(self, url, max_concurrency):
        print(f"Initializing crawler instance with url: {url} and max concurrency {max_concurrency}")
        self.base_url = url
        self.base_domain = get_domain(url)
        self.page_data = {}
        self.visited = []
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(int(self.max_concurrency))
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if normalized_url in self.visited:
                return True
            self.visited.append(normalized_url)
            return False
        return URL_REGEX.match(url)
        
    async def get_html(self, url):
        if not url_is_valid(url):
            raise Exception(f"Invalid URL: '{url}'.")
        
        async with self.session.get(url) as response:
            if response.status >= 400:
                raise Exception(f"there was an error fetching '{url}'. error code: {response.status_code}")
            if not "text/html" in response.headers["content-type"]:
                raise Exception(f"error fetching '{url}'. expected content-type 'text/html', but got '{response.headers["content-type"]}'")    
            return await response.text()
    
    async def crawl_page(self, base_url, current_url=None):
        current_url_normalized = normalize_url(current_url)
        print(f"Crawling on page: {current_url_normalized}")

        if get_domain(base_url) != get_domain(current_url):
            print(f"Reached a link to an external website {current_url}. Returning.")
            return
        if await self.add_page_visit(current_url_normalized):
            print(f"URL {current_url} has already been checked. Returning.")
            return

        async with self.semaphore:
            html = await self.get_html(current_url_normalized)
        current_url_data = extract_page_data(html, base_url)

        async with self.lock:
            self.page_data[current_url_normalized] = current_url_data
 
        print(f"Got {len(current_url_data["outgoing_links"])} links.")
        self.page_data[current_url_normalized] = current_url_data

        async with asyncio.TaskGroup() as tg:
            for url in current_url_data["outgoing_links"]:
                tg.create_task(self.crawl_page(base_url, url))

    async def crawl(self, base_url):
        return await self.crawl_page(self, base_url, base_url, self.page_data)

async def crawl_site_async(url, max_concurrency):
    async with AsyncCrawler(url, max_concurrency) as crawler:
        await crawler.crawl_page(url, url)
    return crawler