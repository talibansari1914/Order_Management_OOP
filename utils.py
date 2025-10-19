# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 18:50:57 2025

@author: talib
"""

def validate_price(price):
    """
    Validates that a price is a positive number (int or float).

    Args:
        price (int | float): The price to validate.

    Raises:
        TypeError: If price is not int or float.
        ValueError: If price is less than or equal to 0.
    """
    # TODO: Ensure price > 0
    if not isinstance(price,(int,float)):
        raise TypeError("Price Type should be '(int)' or '(float)' .")
        
    if price<=0:
        raise ValueError("Price should be greater than 0")
    

def validate_stock(stock):
    """
    Validates that stock is a non-negative integer.

    Args:
        stock (int): The stock quantity to validate.

    Raises:
        TypeError: If stock is not an integer.
        ValueError: If stock is negative.
    """
    # TODO: Ensure stock >= 0
    if not isinstance(stock,(int)):
        raise TypeError("Stock Type should be '(int)'.")
        
    if stock<0:
        raise ValueError("Stock Should be positive.")
    
