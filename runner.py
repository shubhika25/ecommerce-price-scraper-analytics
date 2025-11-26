# # runner.py
# from scrapers.amazon_scrapper import AmazonScraper
# from scrapers.flipkart_scrapper import FlipkartScraper
# from load_to_sql import upsert_product, store_scraped_price

# def scrape_and_store_for_model(amazon_url=None, flipkart_url=None):
#     item = {}
#     a = None
#     f = None

#     # ---- Amazon scrape ----
#     if amazon_url:
#         a = AmazonScraper().extract_product_details(amazon_url)
#         a["amazon_url"] = amazon_url
#         item.update(a)

#     # ---- Flipkart scrape ----
#     if flipkart_url:
#         f = FlipkartScraper().extract_product_details(flipkart_url)
#         f["flipkart_url"] = flipkart_url
#         item.update(f)

#     # Ensure model exists
#     model = item.get("model") or item.get("product_name")

#     # ---- UPSERT product master ----
#     prod_id = upsert_product(
#         product_name=item.get("product_name") or f"Samsung {model}",
#         brand="Samsung",
#         model=model,
#         category="Samsung Smartphones",
#         amazon_url=item.get("amazon_url"),
#         flipkart_url=item.get("flipkart_url")
#     )

#     # ---- Insert price rows ----
#     if a and a.get("price") is not None:
#         store_scraped_price(
#             prod_id, "Amazon",
#             a.get("price"), a.get("availability"), a.get("rating")
#         )

#     if f and f.get("price") is not None:
#         store_scraped_price(
#             prod_id, "Flipkart",
#             f.get("price"), f.get("availability"), f.get("rating")
#         )

#     print("Done. product_id:", prod_id)


# # ------------ TEST RUN --------------
# if __name__ == "__main__":
#     scrape_and_store_for_model(
#         amazon_url="https://www.amazon.in/samsung-Galaxy-Awesome-Storage-Without/dp/B0CXMD1M4W",
#         flipkart_url="https://www.flipkart.com/samsung-galaxy-a35-5g-awesome-lilac-128-gb/p/itm5a31476ca6a35?pid=MOBGYT2HDZYASSZG&lid=LSTMOBGYT2HDZYASSZGOUJTDB"
#     )



# runner.py
from scrapers.amazon_scrapper import AmazonScraper
from scrapers.flipkart_scrapper import FlipkartScraper
from etl.load_to_sql import add_product, store_price

def add_new_product(product_name, amazon_url=None, flipkart_url=None):

    # 1️⃣ Add product record
    if amazon_url:
        pid_a = add_product(product_name , amazon_url)
        print("Amazon product ID:", pid_a)

        # 2️⃣ Scrape Amazon
        a_data = AmazonScraper().scrape(amazon_url)

        # 3️⃣ Store price into price_history
        store_price(
            pid_a, "Amazon",
            a_data["price"], a_data["availability"], a_data["rating"]
        )

    if flipkart_url:
        pid_f = add_product(product_name , flipkart_url)
        print("Flipkart product ID:", pid_f)

        # 2️⃣ Scrape Flipkart
        f_data = FlipkartScraper().scrape(flipkart_url)

        # 3️⃣ Store price into price_history
        store_price(
            pid_f, "Flipkart",
            f_data["price"], f_data["availability"], f_data["rating"]
        )


add_new_product(
    "Samsung Galaxy A56",
    amazon_url="https://www.amazon.in/Samsung-Galaxy-Awesome-Gemini-Intelligence/dp/B0DYDQ7PDN?th=1",
    flipkart_url="https://www.flipkart.com/samsung-galaxy-a56-5g-awesome-graphite-256-gb/p/itm33a726cc39ea5"

)


