import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"

def get_soup(url):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return BeautifulSoup(r.text, "html.parser")
    except:
        return None

def get_categories():
    soup = get_soup(BASE_URL)
    categories = {}
    if not soup:
        return categories
    for cat in soup.select("div.sidebar-nav a.category-link"):
        cat_name = cat.text.strip()
        cat_url = urljoin(BASE_URL, cat['href'])
        categories[cat_name] = cat_url
    return categories

def get_subcategories(cat_url):
    soup = get_soup(cat_url)
    subcats = {}
    if not soup:
        return subcats
    for sub in soup.select("div.sidebar-nav a.subcategory-link"):
        sub_name = sub.text.strip()
        sub_url = urljoin(BASE_URL, sub['href'])
        subcats[sub_name] = sub_url
    return subcats

def get_product_links(subcat_url):
    links = []
    url = subcat_url
    while True:
        soup = get_soup(url)
        if not soup:
            break
        products = soup.select("div.thumbnail a.title")
        if not products:
            break
        for a in products:
            links.append(urljoin(subcat_url, a['href']))
        # next page link
        next_page = soup.select_one("ul.pagination li.active + li a")
        if next_page and next_page.get("href"):
            url = urljoin(subcat_url, next_page["href"])
        else:
            break
    return links