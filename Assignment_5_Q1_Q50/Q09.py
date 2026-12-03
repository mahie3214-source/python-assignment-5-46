filename = "sample.txt"
word = input("Enter word to search: ")
with open(filename, "r") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line, end="")
