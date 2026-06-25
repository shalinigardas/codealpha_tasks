"""
scraper.py

Market Intelligence Data Scraper
"""

from datetime import datetime

from bs4 import BeautifulSoup

from models import Product


class BookScraper:

    def __init__(self, session, logger):
        self.session = session
        self.logger = logger

    def scrape_page(self, url, page_number):

        self.logger.info(f"Scraping Page {page_number}")

        response = self.session.get(url)

        # Fix encoding issues
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "lxml")

        books = []

        articles = soup.find_all("article", class_="product_pod")

        for article in articles:

            title = article.h3.a["title"]

            # Clean price
            price_text = article.find(
                "p",
                class_="price_color"
            ).get_text(strip=True)

            price = (
                price_text
                .replace("Â£", "")
                .replace("£", "")
                .strip()
            )

            try:
                price = float(price)
            except ValueError:
                self.logger.warning(
                    f"Invalid price found: {price_text}"
                )
                continue

            availability = article.find(
                "p",
                class_="instock availability"
            ).get_text(strip=True)

            rating = article.find(
                "p",
                class_="star-rating"
            )["class"][1]

            product = Product(
                title=title,
                price=price,
                availability=availability,
                rating=rating,
                category="Books",
                product_url=url,
                page_number=page_number,
                scraped_at=datetime.now().isoformat(),
                source="BooksToScrape"
            )

            books.append(product)

        self.logger.info(f"Collected {len(books)} products")

        return books