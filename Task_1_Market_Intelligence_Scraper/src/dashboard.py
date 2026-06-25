"""
dashboard.py

Business Dashboard Generator
"""

from pathlib import Path

import matplotlib.pyplot as plt


class Dashboard:

    def __init__(self):

        self.output = Path("reports/charts")
        self.output.mkdir(parents=True, exist_ok=True)

    def price_distribution(self, df):

        plt.figure(figsize=(10, 6))

        plt.hist(df["price"], bins=15)

        plt.title("Price Distribution")

        plt.xlabel("Price (£)")

        plt.ylabel("Number of Products")

        plt.grid(True)

        plt.savefig(self.output / "price_distribution.png")

        plt.close()

    def rating_distribution(self, df):

        plt.figure(figsize=(8, 5))

        df["rating"].value_counts().plot(kind="bar")

        plt.title("Rating Distribution")

        plt.xlabel("Rating")

        plt.ylabel("Count")

        plt.grid(True)

        plt.savefig(self.output / "rating_distribution.png")

        plt.close()

    def top_expensive_products(self, df):

        top = df.sort_values(
            by="price",
            ascending=False
        ).head(10)

        plt.figure(figsize=(12, 6))

        plt.barh(
            top["title"],
            top["price"]
        )

        plt.title("Top 10 Most Expensive Products")

        plt.xlabel("Price (£)")

        plt.tight_layout()

        plt.savefig(
            self.output / "top_expensive_products.png"
        )

        plt.close()