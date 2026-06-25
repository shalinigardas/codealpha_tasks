"""
storytelling.py

Enterprise AI Business Storytelling Engine

Automatically generates business insights.
"""


class BusinessStory:

    @staticmethod
    def generate(kpi):

        story = []

        story.append("========== EXECUTIVE BUSINESS INSIGHTS ==========\n")

        story.append(

            f"Total business sales reached {kpi['Total Sales']}."

        )

        story.append(

            f"Overall profit generated is {kpi['Total Profit']}."

        )

        story.append(

            f"The highest performing region is {kpi['Top Region']}."

        )

        story.append(

            f"The most profitable category is {kpi['Top Category']}."

        )

        story.append(

            f"The largest customer segment is {kpi['Top Segment']}."

        )

        story.append(

            f"The highest revenue customer is {kpi['Top Customer']}."

        )

        story.append(

            f"Average order value stands at {kpi['Average Order Value']}."

        )

        story.append(

            f"Overall profit margin is {kpi['Profit Margin (%)']}%."

        )

        story.append(

            "\nRecommendation: Increase investment in high-performing regions and focus marketing on the top-performing customer segment while optimizing discounts to improve profitability."

        )

        return "\n".join(story)