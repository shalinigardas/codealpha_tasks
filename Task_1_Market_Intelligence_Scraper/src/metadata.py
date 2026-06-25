"""
metadata.py

Pipeline Metadata Generator
"""

import json
from pathlib import Path
from datetime import datetime


class MetadataGenerator:

    def __init__(self):

        self.output = Path("reports")

        self.output.mkdir(
            parents=True,
            exist_ok=True
        )

    def save(
        self,
        total_pages,
        total_products,
        execution_time,
        status
    ):

        metadata = {

            "generated_at": datetime.now().isoformat(),

            "total_pages": total_pages,

            "total_products": total_products,

            "execution_time_seconds": round(
                execution_time,
                2
            ),

            "pipeline_status": status

        }

        with open(

            self.output / "run_metadata.json",

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                metadata,

                file,

                indent=4

            )