"""
loader.py

Enterprise Data Loader

Author: Shalini Gardas

Features
---------
✔ Automatic dataset loading
✔ File validation
✔ Encoding handling
✔ Dataset information
✔ Enterprise error handling
"""

from pathlib import Path
import pandas as pd


class DataLoader:

    def __init__(self):

        self.data_path = Path("data/raw/superstore.csv")

    def load_data(self):

        if not self.data_path.exists():

            raise FileNotFoundError(
                f"\nDataset not found:\n{self.data_path}"
            )

        try:

            df = pd.read_csv(

                self.data_path,

                encoding="latin1"

            )

            print("\n" + "=" * 65)

            print("ENTERPRISE BUSINESS INTELLIGENCE DASHBOARD")

            print("=" * 65)

            print("\nDataset Loaded Successfully\n")

            print("Dataset Shape")

            print(f"Rows    : {df.shape[0]}")

            print(f"Columns : {df.shape[1]}")

            print("\nColumns\n")

            for column in df.columns:

                print(f"✔ {column}")

            print()

            return df

        except Exception as error:

            raise Exception(

                f"\nUnable to load dataset.\n{error}"

            )