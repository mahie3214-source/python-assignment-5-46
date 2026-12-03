filename = "sample.txt"
with open(filename, "r") as file:
    words = file.read().split()
print("Total words:", len(words))
