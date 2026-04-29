import math
import sys
from datetime import datetime
import random


# Global Data
inventory = [
    {"code": "P001", "name": "Notebook", "price": 25.0, "stock": 10},
    {"code": "P002", "name": "Ballpen", "price": 10.0, "stock": 20},
]

transactions = []

def display_inventory():
    print("\n" + "=" * 50)
    print("UM MINIMART INVENTORY".center(50, "="))
    print("=" * 50)
    
    if not inventory:
        print("No products available.")
        return

    for item in inventory:
        print(f"{item['code']} | {item['name'].upper():<15} | " f"Price: ₱{item['price']:.2f} | Stock: {item['stock']}")
    print("=" * 50)

def add_product(code, name, price, stock=0):
    for item in inventory:
        if item['code'] == code:
            print(f"Product with code {code} already exists.")
            return
        
    inventory.append({"code": code, 
                      "name": name, 
                      "price": price, 
                      "stock": stock
                    })
    print(f"Product {name} added successfully.")
    
def update_stock(code, quantity):
    for item in inventory:
        if item['code'] == code:
            if item['stock'] + quantity < 0:
                print(f"Cannot reduce stock below zero. Current stock: {item['stock']}")
            return
            item['stock'] += quantity
            print(f"Stock for {item['name']} updated successfully. New stock: {item['stock']}")
            return
    print(f"Product with code {code} not found.")
    
def search_products(keyword):
    print("\nSearch Results:")
    found = False
    
    for item in inventory:
        if keyword.lower() in item['name'].lower():
            print(f"{item['code']} | {item['name'].upper():<15} | " f"Price: ${item['price']:.2f} | Stock: {item['stock']}")
            found = True

    if not found:
        print(f"No products found matching '{keyword}'.")
        
def log_transaction(**kwargs):
    transactions.append(kwargs)
    
def purchase_product(code, qty):
    for item in inventory:
        if item['code'] == code:
            if qty <= 0:
                print("Quantity must be greater than zero.")
                return
            if item['stock'] < qty:
                print(f"Insufficient stock for {item['name']}. Available: {item['stock']}")
                return
            
            total = item['price'] * qty
            item['stock'] -= qty
            
            receipt_no = random.randint(1000, 9999)
            
            now = datetime.now()
            formatted_date = now.strftime("%Y-%m-%d %H:%M:")    
            
            rounded_total = round(total, 2)
            
            log_transaction(
                code=code,
                qty=qty,
                total=rounded_total,
                date=formatted_date,
            )
            
            print("\n" + "=" * 50)
            print("RECEIPT".center(50, "="))
            print("=" * 50)
            print(f"Receipt No: {receipt_no}")
            print(f"Date: {formatted_date}")
            print("=" * 50)
            print(f"Item: {item['name']}")
            print(f"Quantity: {qty}")
            print(f"Unit Price: ₱{item['price']:.2f}")
            print(f"Total: ₱{rounded_total:.2f}")
            print("=" * 50)
            return
    print(f"Product with code {code} not found.")
    
def delete_product(code):
    global inventory
    for item in inventory:
        if item['code'] == code:
            inventory.remove(item)
            print(f"Product {item['name']} deleted successfully.")
            return
    print(f"Product with code {code} not found.")
    

def main():
    
    if len(sys.argv) > 1:
        print(f"Hello, {sys.argv[1].capitalize}! Welcome to UM Minimart. \n")

    while True:
        print("\n" + "=" * 40)
        print("UM MINIMART MANAGEMENT SYSTEM".center(40, "="))
        print("=" * 40)
        print("[1]. View Products")
        print("[2]. Add Product")
        print("[3]. Update Stock")
        print("[4]. Purchase Product")
        print("[5]. Delete Product")
        print("[6]. Search Product")
        print("[0]. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            display_inventory()
            
        elif choice == '2':
            code = input("Enter product code: ")
            name = input("Enter product name: ")
            try:
                price = float(input("Enter product price: "))
                stock = int(input("Enter initial stock quantity: "))
                if price < 0 or stock < 0:
                    print("Invalid Input.")
                    continue
                add_product(code, name, price, stock)
            except ValueError:
                print("Invalid number.")
                
        elif choice == '3':
            code = input("Enter product code: ").upper()
            try:
                qty = int(input("Enter quantity (+/-): "))
                update_stock(code, qty)
            except ValueError:
                print("Invalid input.")
                
        elif choice == '4':
            code = input("Enter product code: ").upper()
            try:
                qty = int(input("Enter quantity to purchase: "))
                purchase_product(code, qty)
            except ValueError:
                print("Invalid input.")
            
        elif choice == '5':
            code = input("Enter product code: ").upper()
            delete_product(code)
           
        elif choice == '6':
            keyword = input("Enter keyword: ")
            search_products(keyword)
            
        elif choice == '0':
            print("Thank you for using UM Minimart Management System. Goodbye!")
            break
        else:
            print("Invalid choice.")    

if __name__ == "__main__":
    main()    