# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:59:55 2025

@author: talib
"""
from exceptions import ProductNotFoundError
import json
import pandas as pd
from order_item import OrderItem
class Order:
    """
        Initializes the Order with a customer and an empty order_item dictionary.

        Args:
            customer (Customer): The customer placing the order.
        """
    def __init__(self,customer):
        self.customer=customer
        self.order_item={}
        
    def add_order(self,product,quantity):
        """
        Adds a product to the order or updates quantity if already exists.

        Args:
            product (Product): The product to add.
            quantity (int): Number of units.

        Returns:
            str: Confirmation message.
        """
        if product.product_id not in self.order_item:
            self.order_item[product.product_id]=OrderItem(product,quantity)
            return f"'{product.name}' added to order with quantity {quantity}."

            
        else:
            print(f"'{product.name}' is already exist in your order")
            self.order_item[product.product_id].quantity+=quantity
            return f"For '{product.name}' updated quantity '{self.order_item[product.product_id].quantity}'"

        
            
    def cancel_order(self,product):
        """
        Removes a product from the order.

        Args:
            product (Product): The product to remove.

        Raises:
            ProductNotFoundError: If product not in the order.

        Returns:
            str: Confirmation message.
        """
        if product.product_id in self.order_item:
            del self.order_item[product.product_id]
            return f"'{product.name}' has been cancelled"
                
        else:
            raise ProductNotFoundError(f"Error:Product '{product.name}' not found in order")
                
    def show_order(self):
        """
        Prints all items in the order.

        Returns:
            None
        """
        if self.order_item:
            for order in self.order_item.values():
                print(order)
        else:
            print(f"Error:No order is there")
                
    #  NEW: Export order details to JSON file
    def export_to_json(self, filename):
        """
        Exports order details to a JSON file.

        Args:
            filename (str): JSON file path.

        Returns:
            str: Confirmation message.
        """
        data = [
            {
                "Customer Name": self.customer.name,
                "Product": item.product.name,
                "Quantity": item.quantity,
                "Price per unit": item.product.price,
                "Total": item.product.price * item.quantity
            }
            for item in self.order_item.values()
        ]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return f"Order exported to {filename}"
    
    #  NEW: Export order details to CSV file
    def export_to_csv(self, filename):
        """
        Exports order details to a CSV file.

        Args:
            filename (str): CSV file path.

        Returns:
            str: Confirmation message.
        """
        data = [
            {
                "Customer Name": self.customer.name,
                "Product": item.product.name,
                "Quantity": item.quantity,
                "Price per unit": item.product.price,
                "Total": item.product.price * item.quantity
            }
            for item in self.order_item.values()
            
          ]
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding="utf-8")
        return f"Order exported to {filename}"
                    
        