filename = "sample.txt"
with open(filename, "r") as file:
    lines = file.readlines()
print("Total lines:", len(lines))
