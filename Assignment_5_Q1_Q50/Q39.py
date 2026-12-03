with open("sample.txt", "r") as source:
    data = source.read()
with open("reverse.txt", "w") as destination:
    destination.write(data[::-1])
print("Reversed text saved successfully.")
