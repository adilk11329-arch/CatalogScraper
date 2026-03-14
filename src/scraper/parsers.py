from bs4 import BeautifulSoup
import requests

def get_soup(url):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return BeautifulSoup(r.text, "html.parser")
    except:
        return None

def parse_product_page(url):
    soup = get_soup(url)
    if not soup:
        return None
    product = {}
    product['title'] = soup.select_one("h4.title").text.strip() if soup.select_one("h4.title") else ""
    price_text = soup.select_one("h4.price").text if soup.select_one("h4.price") else "0"
    try:
        product['price'] = float(price_text.replace("$",""))
    except:
        product['price'] = 0.0
    product['description'] = soup.select_one("p.description").text.strip() if soup.select_one("p.description") else ""
    product['reviews'] = int(soup.select_one(".ratings p.pull-right").text.split()[0]) if soup.select_one(".ratings p.pull-right") else 0
    product['url'] = url
    return product