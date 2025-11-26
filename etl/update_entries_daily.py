# update_entries_daily.py

from etl.load_to_sql import get_all_products, store_price
from scrapers.amazon_scrapper import AmazonScraper
from scrapers.flipkart_scrapper import FlipkartScraper
from urllib.parse import urlparse


def get_scraper(url):
    """Return appropriate scraper instance + source name based on the URL."""
    u = url.lower()

    if "amazon." in u:
        return AmazonScraper(), "Amazon"

    if "flipkart." in u:
        return FlipkartScraper(), "Flipkart"

    return None, "Unknown"


def update_all_products():
    rows = get_all_products()
    print("Products to update:", len(rows))

    for r in rows:
        product_id, product_name, product_url = r

        scraper, source = get_scraper(product_url)
        if not scraper:
            print("No scraper for:", product_url)
            continue

        try:
            data = scraper.scrape(product_url)
            price = data.get("price")

            if price is not None:
                store_price(
                    product_id,
                    source,
                    price,
                    data.get("availability"),
                    data.get("rating"),
                )
                print(
                    f"[{source}] Inserted price for pid={product_id} price={price}"
                )
            else:
                print(f"[{source}] No price found for pid={product_id}")

        except Exception as e:
            print("Error scraping", product_url, e)


if __name__ == "__main__":
    update_all_products()
