# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:32:00 2025

@author: talib
"""

class Product:
    def __init__(self,product_id,name,price,stock):
        """
        Initializes a Product object with the given details.
        
        Args:
            product_id (int): Unique product ID.
            name (str): Name of the product.
            price (float): Unit price of the product.
            stock (int): Quantity available.
        """
        self.product_id=product_id
        self.name=name
        self.price=price
        self.stock=stock
        
        
    def update_stock(self, quantity):
        """
       Updates the stock quantity for the product.
       
       Args:
           quantity (int/float): Amount to add or subtract from stock.
           
       Returns:
           str: Error message if invalid operation occurs.
       """
        try:
            if not isinstance(quantity, (int,float)):
                raise TypeError('Provide the valid data')
                
            if self.stock+quantity < 0:
                raise ValueError('Stock cannot be less than 0')
                
            self.stock += quantity 
            
        except Exception as e:
            return f'Error : {e}'
       
    def update_price(self, new_price):
        """
        Updates the product's price.
        
        Args:
            new_price (int/float): New price to set.
            
        Returns:
            str: Error message if invalid operation occurs.
        """
        try:
            if not isinstance(new_price, (int,float)):
                raise TypeError('Provide the valid data')
            if new_price < 0:
                raise ValueError('Price is not less then 0')
                
            self.price = new_price
            
        except Exception as e:
            return f'Error : {e}'

    def apply_discount(self, percent):
        """
        Applies a discount to the product's price.
        
        Args:
            percent (int/float): Discount percentage (0-100).
            
        Returns:
            str: Discounted price or error message if invalid percent.
        """
        try:
            if not isinstance(percent,(int,float)):
                raise TypeError('Provide the valid data')
                
            if not (0 <= percent <=100):
                raise ValueError('Discount percent must be between 0 and 100')
                 
            discounted_price= self.price - (self.price * percent/100)
            return f"After Discount Price will be={discounted_price}"
        
        except Exception as e:
            return f'Error: {e}'
        
    def __repr__(self):
        return f"ProductId-'{self.product_id}',Name-'{self.name}',Price:{self.price}',Stock:{self.stock}'"