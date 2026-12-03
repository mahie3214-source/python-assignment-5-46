file = open("sample.txt", "w")
file.write("python is easy and python is popular")
file.close()

word = input("Enter word: ")
file = open("sample.txt", "r")
words = file.read().split()
count = 0
for item in words:
    if item.lower().strip(".,!?") == word.lower():
        count += 1
print("Occurrences:", count)
file.close()