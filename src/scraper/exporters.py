import csv
from collections import defaultdict

def save_products(products, filename="data/products.csv"):
    if not products:
        return
    keys = products[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(products)

def save_summary(products, filename="data/category_summary.csv"):
    summary = defaultdict(lambda: defaultdict(list))
    for p in products:
        cat = p.get('category', 'Unknown')
        sub = p.get('subcategory', 'Unknown')
        summary[cat][sub].append(p.get('price', 0.0))

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Category","Subcategory","TotalProducts","AveragePrice","MinPrice","MaxPrice"])
        for cat, subcats in summary.items():
            for sub, prices in subcats.items():
                total = len(prices)
                avg = round(sum(prices)/total,2) if total else 0
                minp = min(prices) if prices else 0
                maxp = max(prices) if prices else 0
                writer.writerow([cat, sub, total, avg, minp, maxp])