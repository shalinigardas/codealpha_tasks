"""
Data Quality Assessment Module
"""

import pandas as pd


class DataQuality:

    @staticmethod
    def generate_report(df):

        total_records = len(df)

        missing_values = df.isnull().sum().sum()

        duplicate_records = df.duplicated().sum()

        completeness = (
            (
                total_records * len(df.columns) - missing_values
            )
            /
            (total_records * len(df.columns))
        ) * 100

        return {

            "Total Records": total_records,

            "Missing Values": int(missing_values),

            "Duplicate Records": int(duplicate_records),

            "Completeness (%)": round(completeness, 2)

        }