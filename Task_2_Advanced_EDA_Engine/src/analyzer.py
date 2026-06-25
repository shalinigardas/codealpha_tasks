"""
analyzer.py

Enterprise Statistical Analysis Module

Features:
- Descriptive statistics
- Correlation analysis
- Top categories
- Top regions
- Top customers
- Monthly sales trend
"""

import pandas as pd


class DataAnalyzer:

    @staticmethod
    def generate_summary(df):

        summary = {

            "Total Sales": round(df["sales"].sum(), 2),

            "Total Profit": round(df["profit"].sum(), 2),

            "Average Sales": round(df["sales"].mean(), 2),

            "Average Profit": round(df["profit"].mean(), 2),

            "Maximum Sale": round(df["sales"].max(), 2),

            "Maximum Profit": round(df["profit"].max(), 2),

            "Minimum Sale": round(df["sales"].min(), 2),

            "Minimum Profit": round(df["profit"].min(), 2),

            "Total Orders": int(df.shape[0]),

            "Unique Customers": int(df["customer_name"].nunique()),

            "Unique Products": int(df["product_name"].nunique())

        }

        return summary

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

        temp["order_date"] = pd.to_datetime(
            temp["order_date"],
            errors="coerce"
        )

        temp["month"] = temp["order_date"].dt.strftime("%Y-%m")

        return (
            temp.groupby("month")["sales"]
            .sum()
            .sort_index()
        )

    @staticmethod
    def correlation_matrix(df):

        numeric_df = df.select_dtypes(include="number")

        return numeric_df.corr()