from urllib.parse import urlsplit 
from bs4 import BeautifulSoup, Tag

def normalize_url(url):
    url_parts = urlsplit(url)
    trimmed_path = url_parts.path.rstrip("/")
    if bool(url_parts.scheme):
        return f"{url_parts.scheme}://{url_parts.netloc}{url_parts.path}"
    return ""

def get_domain(url: str) -> str:
    url_parts = urlsplit(url)
    if bool(url_parts.hostname):
        return url_parts.hostname
    return ""

def get_root_url(url: str) -> str:
    url_parts = urlsplit(url)
    if bool(url_parts.hostname):
        return f"{url_parts.scheme}://{url_parts.netloc}"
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

def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    a_tags = soup.find_all("a")
    links = []
    for a_tag in a_tags:
        link = a_tag.get("href")
        if link:
            if link[0] == "/":
                links.append(f"{get_root_url(base_url)}{link}")
            elif "http" in link:
                links.append(link)
            else:
                links.append(f"base_url/{link}")
    return links

def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    img_tags = soup.find_all("img")
    images = []
    for img_tag in img_tags:
        img = img_tag.get("src")
        if img:
            if img[0] == "/":
                images.append(f"{base_url}{img}")
            else:
                images.append(img)
    return images

def extract_page_data(html: str, page_url: str):
    return{
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url)
    }