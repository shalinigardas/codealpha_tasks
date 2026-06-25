"""
validator.py

Data Validation Module
"""

from typing import List
from models import Product


class DataValidator:

    @staticmethod
    def validate(products: List[Product]):

        valid_products = []

        for product in products:

            if not product.title:
                continue

            if product.price <= 0:
                continue

            if not product.availability:
                continue

            valid_products.append(product)

        return valid_products