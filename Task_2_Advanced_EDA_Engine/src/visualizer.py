"""
visualizer.py

Enterprise Visualization Engine
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


class Visualizer:

    def __init__(self):

        self.output_path = Path("data/reports/charts")

        self.output_path.mkdir(
            parents=True,
            exist_ok=True
        )

    # -----------------------------------------

    def sales_by_category(self, df):

        sales = (
            df.groupby("category")["sales"]
            .sum()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(8, 5))

        plt.bar(
            sales.index,
            sales.values
        )

        plt.title("Sales by Category")

        plt.xlabel("Category")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(
            self.output_path / "sales_by_category.png"
        )

        plt.close()

    # -----------------------------------------

    def sales_by_region(self, df):

        sales = (
            df.groupby("region")["sales"]
            .sum()
            .sort_values(ascending=False)
        )

        plt.figure(figsize=(8, 5))

        plt.bar(
            sales.index,
            sales.values
        )

        plt.title("Sales by Region")

        plt.xlabel("Region")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(
            self.output_path / "sales_by_region.png"
        )

        plt.close()

    # -----------------------------------------

    def monthly_sales(self, df):

        df = df.copy()

        df["order_date"] = pd.to_datetime(
            df["order_date"],
            errors="coerce"
        )

        monthly = (
            df.groupby(
                df["order_date"].dt.strftime("%Y-%m")
            )["sales"]
            .sum()
        )

        plt.figure(figsize=(10, 5))

        plt.plot(
            monthly.index,
            monthly.values,
            marker="o"
        )

        plt.title("Monthly Sales Trend")

        plt.xlabel("Month")

        plt.ylabel("Sales")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.savefig(
            self.output_path / "monthly_sales.png"
        )

        plt.close()