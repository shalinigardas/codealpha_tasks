"""
main.py

Enterprise Business Analytics & Insight Engine

Author : Shalini Gardas
"""

from loader import DataLoader
from profiler import DataProfiler
from cleaner import DataCleaner
from analyzer import DataAnalyzer
from business_kpi import BusinessKPI
from visualizer import Visualizer
from exporter import DataExporter
from report_generator import ReportGenerator
from logger import setup_logger

logger = setup_logger()

logger.info("=" * 70)
logger.info("ENTERPRISE BUSINESS ANALYTICS & INSIGHT ENGINE STARTED")
logger.info("=" * 70)

# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

loader = DataLoader()

df = loader.load_data()

logger.info("Dataset Loaded Successfully")

# Print columns for debugging
print("\nDetected Columns:\n")
print(df.columns.tolist())
print()

# --------------------------------------------------
# Data Profiling
# --------------------------------------------------

profile = DataProfiler.generate_profile(df)

logger.info("Data Profiling Completed")

# --------------------------------------------------
# Data Cleaning
# --------------------------------------------------

df = DataCleaner.clean(df)

logger.info("Data Cleaning Completed")

# --------------------------------------------------
# Statistical Analysis
# --------------------------------------------------

summary = DataAnalyzer.generate_summary(df)

logger.info("Statistical Analysis Completed")

# --------------------------------------------------
# Business KPI
# --------------------------------------------------

kpi = BusinessKPI.generate(df)

logger.info("Business KPI Generation Completed")

# --------------------------------------------------
# Visualization
# --------------------------------------------------

visualizer = Visualizer()

visualizer.sales_by_category(df)

visualizer.sales_by_region(df)

visualizer.monthly_sales(df)

logger.info("Business Charts Generated")

# --------------------------------------------------
# Export Data
# --------------------------------------------------

exporter = DataExporter()

exporter.export_all(df)

logger.info("CSV / Excel / JSON Export Completed")

# --------------------------------------------------
# Executive Report
# --------------------------------------------------

report = ReportGenerator()

report.generate(

    profile=profile,

    summary=summary,

    kpi=kpi

)

logger.info("Executive Report Generated")

# --------------------------------------------------
# Console Output
# --------------------------------------------------

print("=" * 70)
print("ENTERPRISE BUSINESS ANALYTICS & INSIGHT ENGINE")
print("=" * 70)

print("\nEXECUTIVE KPIs\n")

for key, value in kpi.items():

    print(f"{key:<30}: {value}")

print("\nPipeline Executed Successfully\n")

print("Generated Outputs")

print("✔ data/processed/processed_superstore.csv")
print("✔ data/processed/processed_superstore.xlsx")
print("✔ data/processed/processed_superstore.json")
print("✔ data/reports/Executive_Business_Report.txt")
print("✔ data/reports/charts/sales_by_category.png")
print("✔ data/reports/charts/sales_by_region.png")
print("✔ data/reports/charts/monthly_sales.png")
print("✔ logs/execution.log")

print("\n" + "=" * 70)

logger.info("=" * 70)
logger.info("PIPELINE FINISHED SUCCESSFULLY")
logger.info("=" * 70)