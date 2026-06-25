"""
exporter.py

Enterprise Export Engine

Exports processed datasets into multiple formats.
"""

from pathlib import Path


class DataExporter:

    def __init__(self):

        self.output = Path(

            "data/processed"

        )

        self.output.mkdir(

            parents=True,

            exist_ok=True

        )

    def export_all(self, df):

        df.to_csv(

            self.output /

            "processed_superstore.csv",

            index=False

        )

        df.to_excel(

            self.output /

            "processed_superstore.xlsx",

            index=False

        )

        df.to_json(

            self.output /

            "processed_superstore.json",

            orient="records",

            indent=4

        )