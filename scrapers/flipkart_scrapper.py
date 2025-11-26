# scrapers/flipkart_scraper.py

from scrapers.base_scrapper import BaseScraper
from etl.cleaner import clean_product_name


class FlipkartScraper(BaseScraper):
    def scrape(self, url):
        soup = self.get_page(url)

        # Product Name
        try:
            raw_name = soup.select_one("span.VU-ZEz").get_text(strip=True)
        except:
            raw_name = None

        name = clean_product_name(raw_name)

        # Price
        try:
            price = (
                soup.select_one("div.Nx9bqj.CxhGGd")
                .get_text(strip=True)
                .replace("₹", "")
                .replace(",", "")
            )
        except:
            price = None

        return {
            "product_name": name,
            "price": float(price) if price else None,
            "availability": "In Stock",
            "rating": None,
            "product_url": url,
        }
