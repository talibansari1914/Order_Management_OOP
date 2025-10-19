# -*- coding: utf-8 -*-

from exceptions import InvalidInputError,ProductNotFoundError
from product import Product
class Inventory:
    def __init__(self):
        """
        Initializes an empty inventory.
        """
        self.products={}
        
    def add_product(self,product):
        """
        Adds a product to the inventory.
        
        Args:
            product (Product): The product object to be added.
            
        Returns:
            str: Success or message if product already exists.
            
        Raises:
            InvalidInputError: If the input is not a Product instance.
        """
        
        if not isinstance(product,Product):
            raise InvalidInputError(f"Invalid Product type")
            
            
        if product.product_id not in self.products:
            self.products[product.product_id]=product
            return f"'{product.name}' added to the Products Inventory."
        else:
           # print( f"Already one Product exist on this id.")
            return f"'{product.name}' is already exist"
        
            
    def remove_product(self,product_id):
        """
        Removes a product from the inventory by its ID.
        
        Args:
            product_id (int): ID of the product to remove.
            
        Returns:
            str: Success message on removal.
            
        Raises:
            ProductNotFoundError: If the product_id is not found.
        """
        if product_id in self.products:
            del self.products[product_id]
            return f"Product of '{product_id}' product_id  removed from the Inventory"
        else:
            raise ProductNotFoundError(f"Error:'{product_id }' not found !")
            
    def show_product_details(self):
        """
        Displays details of all products in the inventory.
        
        Raises:
            ProductNotFoundError: If the inventory is empty.
        """
        if self.products:
            for product in self.products.values():
                print( f"{product}")
        else:
            raise ProductNotFoundError(f"Inventory is empty")
            
