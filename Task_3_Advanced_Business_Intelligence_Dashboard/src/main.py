"""
main.py

Enterprise Business Intelligence Dashboard

Author : Shalini Gardas
"""

from loader import DataLoader
from cleaner import DataCleaner
from analyzer import DataAnalyzer
from kpi import KPIEngine
from visualizer import Visualizer
from exporter import DataExporter
from report_generator import ReportGenerator
from storytelling import BusinessStory
from dashboard import Dashboard
from profiler import DataProfiler
from logger import setup_logger


logger = setup_logger()

logger.info("=" * 70)
logger.info("ENTERPRISE BUSINESS INTELLIGENCE DASHBOARD STARTED")
logger.info("=" * 70)

# -------------------------------------------------------
# Load Dataset
# -------------------------------------------------------

loader = DataLoader()

df = loader.load_data()

logger.info("Dataset Loaded Successfully")

# -------------------------------------------------------
# Clean Dataset
# -------------------------------------------------------

df = DataCleaner.clean(df)

logger.info("Data Cleaning Completed")

# -------------------------------------------------------
# Data Profile
# -------------------------------------------------------

profile = DataProfiler.generate_profile(df)

logger.info("Data Profiling Completed")

# -------------------------------------------------------
# Statistical Analysis
# -------------------------------------------------------

summary = DataAnalyzer.summary(df)

logger.info("Statistical Analysis Completed")

# -------------------------------------------------------
# Business KPI Generation
# -------------------------------------------------------

kpi = KPIEngine.generate(df)

logger.info("Business KPI Generation Completed")

# -------------------------------------------------------
# Generate Charts
# -------------------------------------------------------

visualizer = Visualizer()

visualizer.sales_by_category(df)
visualizer.sales_by_region(df)
visualizer.monthly_sales(df)
visualizer.profit_by_category(df)
visualizer.top_customers(df)
visualizer.discount_vs_profit(df)

logger.info("Business Charts Generated")

# -------------------------------------------------------
# Export Processed Data
# -------------------------------------------------------

exporter = DataExporter()

exporter.export_all(df)

logger.info("CSV / Excel / JSON Export Completed")

# -------------------------------------------------------
# Executive Report
# -------------------------------------------------------

report = ReportGenerator()

report.generate(

    profile=profile,

    summary=summary,

    kpi=kpi

)

logger.info("Executive Report Generated")

# -------------------------------------------------------
# AI Business Story
# -------------------------------------------------------

story = BusinessStory.generate(kpi)

print()

print("=" * 70)

print("AI BUSINESS STORY")

print("=" * 70)

print()

print(story)

# -------------------------------------------------------
# Executive Dashboard
# -------------------------------------------------------

Dashboard.display(kpi)

logger.info("Dashboard Displayed")

# -------------------------------------------------------
# Outputs
# -------------------------------------------------------

print()

print("=" * 70)

print("FILES GENERATED")

print("=" * 70)

print()

print("✔ processed_superstore.csv")

print("✔ processed_superstore.xlsx")

print("✔ processed_superstore.json")

print("✔ Executive_Business_Report.txt")

print("✔ sales_by_category.png")

print("✔ sales_by_region.png")

print("✔ monthly_sales.png")

print("✔ profit_by_category.png")

print("✔ top_customers.png")

print("✔ discount_vs_profit.png")

print("✔ execution.log")

print()

print("PROJECT EXECUTED SUCCESSFULLY")

print()

logger.info("=" * 70)
logger.info("PIPELINE FINISHED SUCCESSFULLY")
logger.info("=" * 70)