from scrapers.base_scrapper import BaseScraper
from etl.cleaner import clean_product_name
from bs4 import BeautifulSoup

class AmazonScraper(BaseScraper):
    def scrape(self, url):
        soup = self.get_page(url)

        # Product Name
        try:
            raw_name = soup.select_one("#productTitle").get_text(strip=True)
        except:
            raw_name = None

        name = clean_product_name(raw_name)

        # Price
        try:
            price = soup.select_one(".a-price-whole").get_text(strip=True).replace(",", "")
        except:
            price = None

        return {
            "product_name": name,
            "price": float(price) if price else None,
            "availability": "In Stock",
            "rating": None,
            "product_url": url
        }
