"""
report_generator.py

Enterprise Executive Report Generator

Author : Shalini Gardas

Generates a business summary report automatically.
"""

from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def __init__(self):

        self.report_path = Path("data/reports")

        self.report_path.mkdir(

            parents=True,

            exist_ok=True

        )

    def generate(

        self,

        profile,

        summary,

        kpi

    ):

        report_file = (

            self.report_path /

            "Executive_Business_Report.txt"

        )

        with open(

            report_file,

            "w",

            encoding="utf-8"

        ) as file:

            file.write("=" * 70 + "\n")

            file.write("ENTERPRISE BUSINESS INTELLIGENCE REPORT\n")

            file.write("=" * 70 + "\n\n")

            file.write(

                f"Generated On : {datetime.now()}\n\n"

            )

            file.write("-" * 70 + "\n")

            file.write("DATA PROFILE\n")

            file.write("-" * 70 + "\n")

            for key, value in profile.items():

                file.write(f"{key}: {value}\n")

            file.write("\n")

            file.write("-" * 70 + "\n")

            file.write("STATISTICAL SUMMARY\n")

            file.write("-" * 70 + "\n")

            for key, value in summary.items():

                file.write(f"{key}: {value}\n")

            file.write("\n")

            file.write("-" * 70 + "\n")

            file.write("BUSINESS KPIs\n")

            file.write("-" * 70 + "\n")

            for key, value in kpi.items():

                file.write(f"{key}: {value}\n")

            file.write("\n")

            file.write("=" * 70 + "\n")

            file.write("END OF REPORT\n")

            file.write("=" * 70 + "\n")