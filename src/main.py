from scraper.crawler import get_categories, get_subcategories, get_product_links
from scraper.parsers import parse_product_page
from scraper.exporters import save_products, save_summary
from scraper.utils import deduplicate_products

all_products = []

cats = get_categories()
for cat_name, cat_url in cats.items():
    subcats = get_subcategories(cat_url)
    for sub_name, sub_url in subcats.items():
        links = get_product_links(sub_url)
        for link in links:
            product = parse_product_page(link)
            if product:
                product['category'] = cat_name
                product['subcategory'] = sub_name
                all_products.append(product)

all_products = deduplicate_products(all_products)
save_products(all_products)
save_summary(all_products)

print(f"Scraping complete! Total products: {len(all_products)}")