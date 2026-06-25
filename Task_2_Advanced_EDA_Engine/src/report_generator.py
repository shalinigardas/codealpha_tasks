"""
report_generator.py

Enterprise Executive Report Generator

Creates a professional business report.
"""

from pathlib import Path


class ReportGenerator:

    def __init__(self):

        self.output_path = Path("data/reports")
        self.output_path.mkdir(parents=True, exist_ok=True)

    def generate(self, profile, summary, kpi):

        report_file = self.output_path / "Executive_Business_Report.txt"

        with open(
            report_file,
            "w",
            encoding="utf-8"
        ) as report:

            report.write("=" * 70 + "\n")
            report.write("ENTERPRISE BUSINESS ANALYTICS REPORT\n")
            report.write("=" * 70 + "\n\n")

            report.write("DATA PROFILE\n\n")

            for key, value in profile.items():

                report.write(f"{key}: {value}\n")

            report.write("\n")

            report.write("=" * 70 + "\n")
            report.write("STATISTICAL SUMMARY\n")
            report.write("=" * 70 + "\n\n")

            for key, value in summary.items():

                report.write(f"{key}: {value}\n")

            report.write("\n")

            report.write("=" * 70 + "\n")
            report.write("BUSINESS KPIs\n")
            report.write("=" * 70 + "\n\n")

            for key, value in kpi.items():

                report.write(f"{key}: {value}\n")

            report.write("\n")

            report.write("=" * 70 + "\n")
            report.write("REPORT GENERATED SUCCESSFULLY\n")
            report.write("=" * 70 + "\n")