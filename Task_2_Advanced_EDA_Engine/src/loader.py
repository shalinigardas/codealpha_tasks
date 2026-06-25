"""
loader.py

Enterprise Data Loader
"""

from pathlib import Path
import pandas as pd


class DataLoader:

    def __init__(self):

        self.data_path = Path(__file__).parent.parent / "data" / "raw" / "superstore.csv"

    def load_data(self):

        if not self.data_path.exists():

            raise FileNotFoundError(
                f"\nDataset not found.\nExpected Location:\n{self.data_path}\n"
            )

        df = pd.read_csv(
            self.data_path,
            encoding="latin1"
        )

        return df