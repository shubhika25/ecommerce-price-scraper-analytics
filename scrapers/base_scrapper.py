# # scrapers/base_scraper.py
# import requests
# from bs4 import BeautifulSoup
# from fake_useragent import UserAgent
# import time
# import random
# import re

# class BaseScraper:
#     def __init__(self):
#         ua = UserAgent()
#         self.headers = {"User-Agent": ua.random}

#     def get_page(self, url):
#         time.sleep(random.uniform(1.5, 3.5))  # polite delay
#         response = requests.get(url, headers=self.headers, timeout=15)
#         response.raise_for_status()
#         return BeautifulSoup(response.text, "html.parser")

#     def clean_text(self, text):
#         if text:
#             return text.replace("\n", " ").strip()
#         return None

#     def clean_price(self, price):
#         if price:
#             # Remove currency symbols and non-digit chars
#             clean = re.sub(r'[^\d.]', '', price)
#             try:
#                 return float(clean)
#             except:
#                 return None
#         return None

#     def extract_model(self, product_name):
#         """
#         Lightweight heuristic to extract Samsung model string from product title.
#         Example: 'Samsung Galaxy S24 Ultra (12GB RAM, 256GB Storage)' -> 'Galaxy S24 Ultra'
#         """
#         if not product_name:
#             return None
#         # Normalize
#         name = product_name.replace('-', ' ')
#         # Try patterns like "Galaxy S24 Ultra", "Galaxy A54", "Galaxy M34 5G"
#         m = re.search(r'(Galaxy\s+[A-Za-z0-9]+(?:\s*[A-Za-z0-9]*)?)', name, re.IGNORECASE)
#         if m:
#             return m.group(1).strip()
#         # fallback: return first two tokens after 'Samsung' if present
#         tokens = name.split()
#         for i, t in enumerate(tokens):
#             if t.lower() == 'samsung' and i+1 < len(tokens):
#                 nxt = tokens[i+1]
#                 model_tokens = [nxt]
#                 if i+2 < len(tokens):
#                     # include next token if it's alphanumeric (e.g., 'S24 Ultra')
#                     if re.match(r'[A-Za-z0-9]+', tokens[i+2]):
#                         model_tokens.append(tokens[i+2])
#                 return ' '.join(model_tokens)
#         return None



# scrapers/base_scraper.py
import requests
from bs4 import BeautifulSoup
import time, random, re
from config.configuration import REQUEST_DELAY_MIN, REQUEST_DELAY_MAX

# class BaseScraper:
#     def __init__(self):
#         self.headers = {
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#         }

#     def get_soup(self, url):
#         time.sleep(random.uniform(REQUEST_DELAY_MIN, REQUEST_DELAY_MAX))
#         resp = requests.get(url, headers=self.headers, timeout=15)
#         resp.raise_for_status()
#         return BeautifulSoup(resp.text, "html.parser")

#     @staticmethod
#     def parse_price(text):
#         if not text:
#             return None
#         p = re.sub(r'[^\d.]', '', text)
#         try:
#             return float(p)
#         except:
#             return None



import requests
from bs4 import BeautifulSoup

class BaseScraper:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Language": "en-US,en;q=0.9",
    }

    def get_page(self, url):
        resp = requests.get(url, headers=self.headers)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, "html.parser")

