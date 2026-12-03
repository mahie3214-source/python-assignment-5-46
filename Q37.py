file = open("sample.txt", "w")
file.write("Apple is red.\nBanana is yellow.\nAvocado is green.")
file.close()

character = input("Enter starting character: ")
file = open("sample.txt", "r")
for line in file:
    if line.startswith(character):
        print(line, end="")
file.close()