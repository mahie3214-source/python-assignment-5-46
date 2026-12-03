with open("sample.txt", "r") as source:
    data = source.read()
with open("uppercase.txt", "w") as destination:
    destination.write(data.upper())
print("Uppercase text saved successfully.")
