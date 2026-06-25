"""
analyzer.py

Enterprise Business Analytics Engine

Features
---------
✔ Descriptive Statistics
✔ Correlation Matrix
✔ Top Categories
✔ Top Regions
✔ Top Customers
✔ Monthly Sales Trend
"""

import pandas as pd


class DataAnalyzer:

    @staticmethod
    def summary(df):

        return {

            "Total Rows": len(df),

            "Total Columns": len(df.columns),

            "Missing Values": int(df.isnull().sum().sum()),

            "Duplicate Rows": int(df.duplicated().sum()),

            "Memory Usage (MB)": round(

                df.memory_usage(deep=True).sum() / 1024 / 1024,

                2

            )

        }

    @staticmethod
    def descriptive_statistics(df):

        return df.describe(include="all")

    @staticmethod
    def correlation(df):

        numeric_df = df.select_dtypes(include="number")

        return numeric_df.corr()

    @staticmethod
    def top_categories(df):

        return (

            df.groupby("category")["sales"]

            .sum()

            .sort_values(ascending=False)

        )

    @staticmethod
    def top_regions(df):

        return (

            df.groupby("region")["sales"]

            .sum()

            .sort_values(ascending=False)

        )

    @staticmethod
    def top_customers(df):

        return (

            df.groupby("customer_name")["sales"]

            .sum()

            .sort_values(ascending=False)

            .head(10)

        )

    @staticmethod
    def monthly_sales(df):

        temp = df.copy()

        temp["month"] = temp["order_date"].dt.strftime("%Y-%m")

        return (

            temp.groupby("month")["sales"]

            .sum()

            .sort_index()

        )