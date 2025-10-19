#  Order Management System

A simple Python-based  Order Management System.  
This project demonstrates object-oriented programming (OOP) concepts, exception handling, and data export functionalities using JSON and CSV. It allows you to manage products, customers, and orders while keeping track of inventory and generating reports

## Table of Contents
- [Features](#features)
- [Usage](#usage)
- [Classes & Modules](#classes--modules)
- [Exception Handling](#exception-handling)
- [Sample Output](#sample-output)

## Features
- Add, remove, and view products in inventory.
- Place and cancel orders for customers.
- Automatic quantity updates for existing orders.
- Apply discounts and update stock/prices for products.
- Export order details to JSON and CSV.
- Generate reports:
  - Total inventory value.
  - Low stock items.
  - Export inventory to JSON and CSV.
- Custom exception handling for invalid input or missing products.

## Usage
- Create a sample customer and products.
- Add products to the inventory.
- Place orders for the customer.
- Export orders to JSON and CSV.
- Display total inventory value and low-stock items.

## Classes & Modules
- Customer: Represents a customer with ID, name, email, and phone.
- Product: Represents a product with ID, name, price, and stock.
- Inventory: Manages product addition, removal, and display.
- OrderItem: Represents a single product and quantity in an order.
- Order: Manages orders for a customer, including add, cancel, show, and export functionalities.
- Report: Generates inventory reports and exports data.
- Utils: Validation functions for price and stock.
- Exceptions: Custom exception classes:
       - InvalidInputError
       - ProductNotFoundError

## Sample Output
- 'Laptop' added to the Products Inventory.
- 'Mouse' added to the Products Inventory.
- 'Laptop' added to order with quantity 1.
- 'Mouse' added to order with quantity 2.
- Confirm your order-(product_name:Laptop,quantity:1)
- Confirm your order-(product_name:Mouse,quantity:2)
- Order exported to order_details.json
- Order exported to order_details.csv
**========Inventory Value=========**
- Total Inventory Value=54000
- 'Laptop' has sufficient stock
- 'Mouse' has sufficient stock

## Author
- Abbu Talib Ansari | GitHub(@talibansari1914)
- Developed in: Spyder IDE
- Built with for learning OOP & Python.
