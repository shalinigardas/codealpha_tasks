"""
analytics.py

Business KPI Generator
"""

import pandas as pd


class Analytics:

    @staticmethod
    def generate(df):

        report = {

            "Total Products": len(df),

            "Average Price": round(df["price"].mean(), 2),

            "Highest Price": round(df["price"].max(), 2),

            "Lowest Price": round(df["price"].min(), 2),

            "Products In Stock":
                df["availability"].str.contains("In stock").sum()

        }

        return report