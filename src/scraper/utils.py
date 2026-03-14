def deduplicate_products(products):
    seen = set()
    unique = []
    for p in products:
        if p['url'] not in seen:
            unique.append(p)
            seen.add(p['url'])
    return unique