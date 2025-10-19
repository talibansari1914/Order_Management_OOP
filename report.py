# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 19:01:04 2025

@author: talib
"""

import json
import csv
import pandas as pd
class Report:
    """
    A class to generate reports for the inventory.
    """
    def __init__(self, inventory):
        """
        Initializes the Report with an Inventory object.

        Args:
            inventory (Inventory): The inventory to report on.
        """
        self.inv = inventory

    def total_inventory_value(self):
        """
        Calculates the total monetary value of all products in inventory.

        Returns:
            str: Formatted total inventory value.
        """
        # TODO: Calculate total value of inventory
        print("========Inventory Value=========")
        total_value=0
        for product in self.inv.products.values():
            value=product.price*product.stock
            total_value+=value
        print(f"Total Inventory Value={total_value}")
        return f"Total Inventory Value={total_value}"

    def low_stock_items(self, threshold=5):
        """
        Identifies products with stock lower than the specified threshold.

        Args:
            threshold (int): Stock quantity threshold to consider low. Default is 5.

        Returns:
            list: List of products with low stock.
        """
        # TODO: Return list of items with stock < threshold
        low_stock=[]
        for product in self.inv.products.values():
            
            if product.stock < threshold:
                print(f" '{product.name}' has left only '{product.stock}' stock")
                low_stock.append((product.name,product.stock))
                
        if not low_stock:
            print(f"  All Products has sufficient stock")
        return low_stock
            
    

    def export_to_json(self, filename):
        """
        Exports all product details from inventory to a JSON file.

        Args:
            filename (str): File path for the JSON output.

        Returns:
            str: Confirmation message.
        """
        # TODO: Export product details into JSON file
        print("======Exporting Data into json file======")
        data=[{"ID":product.product_id,"name":product.name,"price":product.price,"stock":product.stock}
              for product in self.inv.products.values()]
        
        with open(filename,"w",encoding="utf-8") as f:
            json.dump(data,f,indent=2,ensure_ascii=False)
        return "Data Exported to the json file"

    def export_to_csv(self, filename):
        """
        Exports all product details from inventory to a CSV file.

        Args:
            filename (str): File path for the CSV output.

        Returns:
            str: Confirmation message.
        """
        # TODO: Export product details into CSV file
        
        print("=====Exporting Data To The Csv File=====")
        data=[
            {"ID":product.product_id,"name":product.name,"price":product.price,"stock":product.stock}
            for product in self.inv.products.values()]
        df=pd.DataFrame(data)
        df.to_csv(filename,index=False,encoding="utf-8")
        return "Data Exported to the csv file"
