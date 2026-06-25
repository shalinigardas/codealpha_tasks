"""
exporter.py

Professional Export Engine
"""

import json
from pathlib import Path

import pandas as pd


class DataExporter:

    def __init__(self):

        self.export_path = Path("data/exports")
        self.export_path.mkdir(parents=True, exist_ok=True)

    def export_csv(self, df):

        df.to_csv(
            self.export_path / "market_data.csv",
            index=False
        )

    def export_excel(self, df):

        df.to_excel(
            self.export_path / "market_data.xlsx",
            index=False
        )

    def export_json(self, df):

        with open(
            self.export_path / "market_data.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                df.to_dict(orient="records"),
                file,
                indent=4,
                ensure_ascii=False
            )