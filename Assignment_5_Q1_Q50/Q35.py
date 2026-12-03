word = input("Enter word to search: ")
with open("sample.txt", "r") as file:
    words = file.read().lower().split()
if word.lower() in words:
    print("Word exists in the file.")
else:
    print("Word does not exist in the file.")
