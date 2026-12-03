file = open("sample.txt", "w")
file.write("Python is a programming language.")
file.close()

word = input("Enter word to search: ")
file = open("sample.txt", "r")
data = file.read()
if word.lower() in data.lower():
    print("Word exists in the file.")
else:
    print("Word does not exist in the file.")
file.close()