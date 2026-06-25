"""
cleaner.py

Enterprise Data Cleaning Engine

Features
---------
✔ Standardize column names
✔ Remove duplicates
✔ Handle missing values
✔ Convert date columns
✔ Optimize data types
"""

import pandas as pd


class DataCleaner:

    @staticmethod
    def clean(df):

        df = df.copy()

        # ---------------------------------
        # Standardize column names
        # ---------------------------------

        df.columns = (

            df.columns

            .str.strip()

            .str.lower()

            .str.replace(" ", "_")

            .str.replace("-", "_")

        )

        # ---------------------------------
        # Remove duplicate rows
        # ---------------------------------

        df.drop_duplicates(inplace=True)

        # ---------------------------------
        # Convert dates
        # ---------------------------------

        if "order_date" in df.columns:

            df["order_date"] = pd.to_datetime(

                df["order_date"],

                errors="coerce"

            )

        if "ship_date" in df.columns:

            df["ship_date"] = pd.to_datetime(

                df["ship_date"],

                errors="coerce"

            )

        # ---------------------------------
        # Fill numeric missing values
        # ---------------------------------

        numeric_columns = df.select_dtypes(

            include="number"

        ).columns

        for column in numeric_columns:

            df[column] = df[column].fillna(

                df[column].median()

            )

        # ---------------------------------
        # Fill categorical missing values
        # ---------------------------------

        categorical_columns = df.select_dtypes(

            exclude="number"

        ).columns

        for column in categorical_columns:

            df[column] = df[column].fillna(

                "Unknown"

            )

        return df