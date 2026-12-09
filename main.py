import sys
import re
import requests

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
    if response.headers["content-type"] != "text/html":
        raise Exception(f"error fetching '{url}'. expected content-type 'text/html', but got '{response.headers["content-type"]}'")
    return response.content

def main() -> None:
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    elif len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit(1)

    BASE_URL = sys.argv[1]
    print(f"starting crawl of: {BASE_URL}")
    print(get_html(BASE_URL))

if __name__ == "__main__":
    main()