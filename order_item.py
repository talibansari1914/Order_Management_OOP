# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:35:13 2025

@author: talib
"""

class OrderItem:
    """
    Represents a single item in an order.
    
    Attributes:
        product (Product): The product being ordered.
        quantity (int): Quantity of the product in the order.
    """
    def __init__(self,product,quantity):
        self.product=product
        self.quantity=quantity
        
    def __repr__(self):
        return f"Confirm your order-(product_name:{self.product.name},quantity:{self.quantity})"