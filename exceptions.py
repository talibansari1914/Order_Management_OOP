# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:57:57 2025

@author: talib
"""
# Raised when a function receives an invalid input type or value.
# Example: Adding a product that is not a 'Product' object to Inventory.
class InvalidInputError(Exception):
    pass

# Raised when a requested product is not found in inventory or an order.
# Example: Removing a product from inventory that does not exist.
class ProductNotFoundError(Exception):
    pass
