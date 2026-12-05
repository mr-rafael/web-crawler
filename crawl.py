from urllib.parse import urlsplit 
from bs4 import BeautifulSoup, Tag

def normalize_url(url):
    url_parts = urlsplit(url)
    trimmed_path = url_parts.path.rstrip("/")
    if bool(url_parts.scheme):
        return f"{url_parts.hostname}{trimmed_path}"
    return ""

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    first_h1 = soup.find('h1')
    if first_h1:
        return first_h1.text
    first_h2 = soup.find('h2')
    if first_h2:
        return first_h2.text
    return ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    main = soup.find('main')
    if main:
        main_p = main.find('p')
        if main_p:
            return main_p.text
    first_p = soup.find('p')
    if first_p:
        return first_p.text
    return ""