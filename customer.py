# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 12:27:06 2025

@author: talib
"""

class Customer:
    def __init__(self,customer_id,name,e_mail,phone_no):
        """
        Initializes a Customer object with the given details.
        
        Args:
            customer_id (int): Unique customer ID.
            name (str): Customer's name.
            e_mail (str): Customer's email.
            phone_no (str): Customer's phone number.
        """
        self.customer_id=customer_id
        self.name=name
        self.e_mail=e_mail
        self.phone_no=phone_no
        
    def __repr__(self):
        return f"CustomerId-'{self.customer_id}',Name-'{self.name}',emailId-'{self.e_mail}',Phone_no-{self.phone_no}"
    
    
