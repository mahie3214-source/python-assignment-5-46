with open("sample.txt", "r") as file:
    words = file.read().split()
if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
else:
    print("File is empty.")
