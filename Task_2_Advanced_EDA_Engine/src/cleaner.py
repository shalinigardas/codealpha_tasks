"""
cleaner.py

Enterprise Data Cleaning Module

Features:
- Remove duplicate records
- Standardize column names
- Convert date columns
- Fill missing values
- Optimize data types
"""

import pandas as pd


class DataCleaner:

    @staticmethod
    def clean(df):

        # Create copy
        df = df.copy()

        # Standardize column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
        )

        # Remove duplicate records
        df.drop_duplicates(inplace=True)

        # Convert date columns
        date_columns = [
            "order_date",
            "ship_date"
        ]

        for column in date_columns:

            if column in df.columns:

                df[column] = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

        # Fill missing values

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        categorical_columns = df.select_dtypes(
            exclude="number"
        ).columns

        for column in numeric_columns:

            df[column] = df[column].fillna(
                df[column].median()
            )

        for column in categorical_columns:

            df[column] = df[column].fillna(
                "Unknown"
            )

        # Optimize integer columns

        for column in numeric_columns:

            if pd.api.types.is_integer_dtype(df[column]):

                df[column] = pd.to_numeric(
                    df[column],
                    downcast="integer"
                )

        return df