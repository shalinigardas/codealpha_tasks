"""
profiler.py

Enterprise Data Profiling Module
"""

import pandas as pd


class DataProfiler:

    @staticmethod
    def generate_profile(df):

        profile = {

            "Total Rows": df.shape[0],

            "Total Columns": df.shape[1],

            "Missing Values": df.isnull().sum().sum(),

            "Duplicate Rows": df.duplicated().sum(),

            "Memory Usage (MB)": round(
                df.memory_usage(deep=True).sum() / 1024 / 1024,
                2
            ),

            "Numeric Columns": len(
                df.select_dtypes(include="number").columns
            ),

            "Categorical Columns": len(
                df.select_dtypes(include="object").columns
            )

        }

        return profile