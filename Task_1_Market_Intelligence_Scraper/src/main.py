import pandas as pd

from logger import setup_logger
from session_manager import SessionManager
from scraper import BookScraper
from validator import DataValidator
from data_quality import DataQuality

logger = setup_logger()

logger.info("=" * 50)
logger.info("MARKET INTELLIGENCE PIPELINE STARTED")

session = SessionManager()

scraper = BookScraper(session, logger)

all_products = []

# Scrape first page (we will change to 50 pages later)
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

for page in range(1, 51):

    url = BASE_URL.format(page)

    products = scraper.scrape_page(url, page)

    all_products.extend(products)

# Validate data
valid_products = DataValidator.validate(all_products)

# Convert objects into DataFrame
df = pd.DataFrame([product.__dict__ for product in valid_products])

# Generate Data Quality Report
quality_report = DataQuality.generate_report(df)

logger.info("")

logger.info("========== DATA QUALITY REPORT ==========")

for key, value in quality_report.items():
    logger.info(f"{key}: {value}")

logger.info("=========================================")

session.close()

logger.info("PIPELINE FINISHED SUCCESSFULLY")