"""
Data models for Market Intelligence Data Pipeline
"""

from dataclasses import dataclass


@dataclass
class Product:

    title: str
    price: float
    availability: str
    rating: str
    category: str
    product_url: str
    page_number: int
    scraped_at: str
    source: str