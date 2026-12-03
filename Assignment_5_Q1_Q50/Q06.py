filename = "sample.txt"
with open(filename, "r") as file:
    data = file.read()
print("Total characters:", len(data))
