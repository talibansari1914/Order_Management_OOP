# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 00:01:43 2025

@author: talib
"""
from exceptions import InvalidInputError,ProductNotFoundError
from customer import Customer
from product import Product
from inventory import Inventory
from order_item import OrderItem
from utils import validate_price,validate_stock
from oorder import Order
from report import Report

def main():
    """
   Main function to demonstrate inventory and order operations.
   """
    try:
        # create customer
        c1 = Customer(1, "Talib", "talib@example.com", "9876543210")
        # create product
        p1 = Product(101, "Laptop", 50000, 10)
        p2 = Product(102, "Mouse", 800, 50)
    
        # Initialize Inventory and add products
        inv = Inventory()
        print(inv.add_product(p1))
        print(inv.add_product(p2))
        
        # Place Orders
        order = Order(c1)
        print(order.add_order(p1, 1))
        print(order.add_order(p2, 2))
        order.show_order()

 # Export order
        print(order.export_to_json("order_details.json"))
        print(order.export_to_csv("order_details.csv"))

        report = Report(inv)
        report.total_inventory_value()
        print(report.low_stock_items())

    except InvalidInputError as e:
        print(f"Invalid Input: {e}")
    except ProductNotFoundError as e:
        print(f"Product Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")

if __name__ == "__main__":
    main()
