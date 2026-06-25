"""
profiler.py

Enterprise Data Profiling Module
"""

class DataProfiler:

    @staticmethod
    def generate_profile(df):

        profile = {

            "Total Rows": len(df),

            "Total Columns": len(df.columns),

            "Missing Values": int(df.isnull().sum().sum()),

            "Duplicate Rows": int(df.duplicated().sum()),

            "Memory Usage (MB)": round(
                df.memory_usage(deep=True).sum() / 1024 / 1024,
                2
            ),

            "Numeric Columns": len(
                df.select_dtypes(include="number").columns
            ),

            "Categorical Columns": len(
                df.select_dtypes(exclude="number").columns
            )

        }

        return profile