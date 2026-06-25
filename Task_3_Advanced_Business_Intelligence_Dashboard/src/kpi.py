"""
kpi.py

Enterprise KPI Generator

Produces executive business metrics.
"""


class KPIEngine:

    @staticmethod
    def generate(df):

        return {

            "Total Sales":

                round(df["sales"].sum(), 2),

            "Total Profit":

                round(df["profit"].sum(), 2),

            "Average Order Value":

                round(df["sales"].mean(), 2),

            "Profit Margin (%)":

                round(

                    (df["profit"].sum() /

                     df["sales"].sum()) * 100,

                    2

                ),

            "Total Orders":

                df["order_id"].nunique(),

            "Top Category":

                df.groupby("category")["sales"]

                .sum()

                .idxmax(),

            "Top Region":

                df.groupby("region")["sales"]

                .sum()

                .idxmax(),

            "Top Segment":

                df.groupby("segment")["sales"]

                .sum()

                .idxmax(),

            "Top Customer":

                df.groupby("customer_name")["sales"]

                .sum()

                .idxmax()

        }