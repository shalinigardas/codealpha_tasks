"""
visualizer.py

Enterprise Business Visualization Engine

Author : Shalini Gardas

Features
---------
✔ Sales by Category
✔ Sales by Region
✔ Monthly Sales Trend
✔ Profit by Category
✔ Top 10 Customers
✔ Discount vs Profit Analysis
✔ Export Charts Automatically
"""

from pathlib import Path

import matplotlib.pyplot as plt

import pandas as pd


class Visualizer:

    def __init__(self):

        self.chart_path = Path("data/reports/charts")

        self.chart_path.mkdir(

            parents=True,

            exist_ok=True

        )

    def sales_by_category(self, df):

        sales = (

            df.groupby("category")["sales"]

            .sum()

            .sort_values(ascending=False)

        )

        plt.figure(figsize=(9, 5))

        plt.bar(

            sales.index,

            sales.values

        )

        plt.title("Sales by Category")

        plt.xlabel("Category")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "sales_by_category.png"

        )

        plt.close()

    def sales_by_region(self, df):

        sales = (

            df.groupby("region")["sales"]

            .sum()

            .sort_values(ascending=False)

        )

        plt.figure(figsize=(9, 5))

        plt.bar(

            sales.index,

            sales.values

        )

        plt.title("Sales by Region")

        plt.xlabel("Region")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "sales_by_region.png"

        )

        plt.close()

    def monthly_sales(self, df):

        temp = df.copy()

        temp["order_date"] = pd.to_datetime(

            temp["order_date"]

        )

        monthly = (

            temp.groupby(

                temp["order_date"].dt.strftime("%Y-%m")

            )["sales"]

            .sum()

        )

        plt.figure(figsize=(10, 5))

        plt.plot(

            monthly.index,

            monthly.values,

            marker="o"

        )

        plt.xticks(rotation=45)

        plt.title("Monthly Sales Trend")

        plt.xlabel("Month")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "monthly_sales.png"

        )

        plt.close()

    def profit_by_category(self, df):

        profit = (

            df.groupby("category")["profit"]

            .sum()

            .sort_values(ascending=False)

        )

        plt.figure(figsize=(9, 5))

        plt.bar(

            profit.index,

            profit.values

        )

        plt.title("Profit by Category")

        plt.xlabel("Category")

        plt.ylabel("Profit")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "profit_by_category.png"

        )

        plt.close()

    def top_customers(self, df):

        customers = (

            df.groupby("customer_name")["sales"]

            .sum()

            .sort_values(ascending=False)

            .head(10)

        )

        plt.figure(figsize=(10, 6))

        plt.barh(

            customers.index,

            customers.values

        )

        plt.title("Top 10 Customers")

        plt.xlabel("Sales")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "top_customers.png"

        )

        plt.close()

    def discount_vs_profit(self, df):

        plt.figure(figsize=(8, 6))

        plt.scatter(

            df["discount"],

            df["profit"],

            alpha=0.5

        )

        plt.title("Discount vs Profit")

        plt.xlabel("Discount")

        plt.ylabel("Profit")

        plt.tight_layout()

        plt.savefig(

            self.chart_path /

            "discount_vs_profit.png"

        )

        plt.close()