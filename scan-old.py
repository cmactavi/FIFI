import streamlit as st
import serial
import csv
import os
import sys
import time
from datetime import datetime

PORT = "/dev/serial0"
BAUD = 9600

def show():
    st.header("🔍 Scan")

    st.write("Scanner interface will go here.")
    st.date_input("Best before date")


    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()

# def searchKeyword():
# 	products = []
# 	searched = []
# 	keyword = input("Enter the name, brand or category of the product: ")
# 	keyword = keyword.lower()
# 	with open("inventory.csv", "r") as inventory:
# 		reader = csv.DictReader(inventory)
# 		for row in reader:
# 			products.append(row)
# 		for item in products:
# 			if keyword in item["name"].lower() or keyword in item["brand"].lower() or keyword in item["category"].lower():
# 				searched.append(item)
# 	toSort = {item["barcode"]: item for item in searched}
# 	displaySearched = sortExpiry(searched)
# 	for item in displaySearched:
# 		print(item)
# 
# def scanIntoInv():
# 	found = False
# 	with serial.Serial(PORT,BAUD,timeout=1) as ser:
# 		print(f"Listening on {PORT}@{BAUD} baud...")
# 		while True:
# 			raw = ser.readline()
# 			code = raw.decode("ascii", "ignore").strip()
# 			if code:
# 				print(f"Scanned: {code}")
# 				with open('library.csv', 'r') as library:
# 					reader = csv.DictReader(library)
# 					products = [row for row in reader]
# 					for item in products:
# 						if item['barcode'] == code:
# 							print(item)
# 							with open("inventory.csv", "a", newline="") as inventory:
# 								fieldnames = ["barcode", "name", "brand", "category", "expiry date"]
# 								expiry = input("Enter the expiry date (yyyy/mm/dd): ")
# 								newitem = {
# 									"barcode": item["barcode"],
# 									"name": item["name"],
# 									"brand": item["brand"],
# 									"category": item["category"],
# 									"expiry date": expiry
# 									}
# 								print("adding to inventory...")
# 								print(newitem)
# 								with open('inventory.csv', 'a') as inventory:
# 									writer = csv.DictWriter(inventory, fieldnames = fieldnames)
# 									writer.writerow(newitem)
# 							found = True
# 							break
# 					if not found:
# 						print("not found")
# 						name = input("Enter the name of this product: ")
# 						brand = input("Enter the brand of this product: ")
# 						category = input("Enter the category of this product: ")
# 						expiry = input("Enter the expiry date of this product (yyyy/mm/dd): ")
# 						name = name.lower()
# 						brand = brand.lower()
# 						category = category.lower()
# 						fieldnames = ["barcode", "name", "brand", "category"]
# 						newlib = {
# 							"barcode": code,
# 							"name": name,
# 							"brand": brand,
# 							"category": category
# 							}
# 						with open("library.csv", "a", newline="") as library:
# 							writer = csv.DictWriter(library, fieldnames = fieldnames)
# 							writer.writerow(newlib)
# 						print("adding to inventory...")
# 						with open("inventory.csv", "a", newline="") as inventory:
# 							fieldnames = ["barcode", "name", "brand", "category", "expiry date"]
# 							newitem = {
# 								"barcode": code,
# 								"name": name,
# 								"brand": brand,
# 								"category": category,
# 								"expiry date": expiry
# 								}
# 							print(newitem)
# 							with open('inventory.csv', 'a') as inventory:
# 								writer = csv.DictWriter(inventory, fieldnames = fieldnames)
# 								writer.writerow(newitem)
# 
# searchKeyword()