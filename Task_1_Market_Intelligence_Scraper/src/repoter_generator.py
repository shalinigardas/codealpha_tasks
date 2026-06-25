"""
report_generator.py

Business Report Generator
"""

from pathlib import Path
from datetime import datetime


class ReportGenerator:

    @staticmethod
    def generate(kpis):

        reports_path = Path("reports")
        reports_path.mkdir(exist_ok=True)

        report = f"""
========================================

MARKET INTELLIGENCE REPORT

Generated : {datetime.now()}

----------------------------------------

Total Products : {kpis["Total Products"]}

Average Price : {kpis["Average Price"]}

Highest Price : {kpis["Highest Price"]}

Lowest Price : {kpis["Lowest Price"]}

Products In Stock : {kpis["Products In Stock"]}

========================================
"""

        with open(
            reports_path / "market_report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)