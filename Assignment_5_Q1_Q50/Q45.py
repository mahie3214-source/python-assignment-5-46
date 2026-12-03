import os

directory = input("Enter directory name: ")
os.makedirs(directory, exist_ok=True)
print("Directory created successfully.")
