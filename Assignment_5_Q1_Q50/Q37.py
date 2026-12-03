character = input("Enter starting character: ")
with open("sample.txt", "r") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
