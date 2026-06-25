"""
business_kpi.py

Enterprise Business KPI Engine

Generates executive level KPIs for business reporting.
"""

class BusinessKPI:

    @staticmethod
    def generate(df):

        total_sales = round(df["sales"].sum(), 2)

        total_profit = round(df["profit"].sum(), 2)

        total_orders = len(df)

        average_order_value = round(
            total_sales / total_orders,
            2
        )

        profit_margin = round(
            (total_profit / total_sales) * 100,
            2
        )

        top_region = (
            df.groupby("region")["sales"]
            .sum()
            .idxmax()
        )

        top_category = (
            df.groupby("category")["sales"]
            .sum()
            .idxmax()
        )

        top_segment = (
            df.groupby("segment")["sales"]
            .sum()
            .idxmax()
        )

        top_customer = (
            df.groupby("customer_name")["sales"]
            .sum()
            .idxmax()
        )

        best_shipping_mode = (
            df.groupby("ship_mode")["sales"]
            .sum()
            .idxmax()
        )

        return {

            "Total Sales": total_sales,

            "Total Profit": total_profit,

            "Average Order Value": average_order_value,

            "Profit Margin (%)": profit_margin,

            "Top Region": top_region,

            "Top Category": top_category,

            "Top Segment": top_segment,

            "Top Customer": top_customer,

            "Best Shipping Mode": best_shipping_mode

        }