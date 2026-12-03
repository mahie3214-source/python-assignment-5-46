with open("sample.txt", "r+") as file:
    old_data = file.read()
    file.seek(0)
    file.write("Updated text. ")
    print("Original contents:", old_data)
print("File updated successfully.")
