"""
Business Analytics Module
"""

import pandas as pd


class BusinessAnalytics:

    @staticmethod
    def generate_summary(df):

        summary = {
            "Total Products": len(df),
            "Average Price": round(df["price"].mean(), 2),
            "Median Price": round(df["price"].median(), 2),
            "Maximum Price": round(df["price"].max(), 2),
            "Minimum Price": round(df["price"].min(), 2),
            "Total In Stock": df["availability"].str.contains(
                "In stock", case=False
            ).sum()
        }

        return summary

    @staticmethod
    def top_expensive_products(df):

        return df.sort_values(
            by="price",
            ascending=False
        ).head(10)

    @staticmethod
    def cheapest_products(df):

        return df.sort_values(
            by="price"
        ).head(10)