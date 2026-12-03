word = input("Enter word to count: ")
with open("sample.txt", "r") as file:
    words = file.read().lower().split()
print("Occurrences:", words.count(word.lower()))
