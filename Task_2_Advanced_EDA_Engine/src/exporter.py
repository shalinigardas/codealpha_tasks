"""
exporter.py

Enterprise Export Engine

Exports processed business data into multiple formats.
"""

from pathlib import Path
import json


class DataExporter:

    def __init__(self):

        self.output_path = Path("data/processed")
        self.output_path.mkdir(parents=True, exist_ok=True)

    def export_csv(self, df):

        df.to_csv(
            self.output_path / "processed_superstore.csv",
            index=False
        )

    def export_excel(self, df):

        df.to_excel(
            self.output_path / "processed_superstore.xlsx",
            index=False
        )

    def export_json(self, df):

        with open(
            self.output_path / "processed_superstore.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                df.to_dict(orient="records"),
                file,
                indent=4,
                ensure_ascii=False,
                default=str
            )

    def export_all(self, df):

        self.export_csv(df)

        self.export_excel(df)

        self.export_json(df)