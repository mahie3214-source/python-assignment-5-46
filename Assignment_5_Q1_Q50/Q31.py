with open("sample.txt", "r") as file:
    data = file.read().lower()
count = 0
for character in data:
    if character in "aeiou":
        count += 1
print("Number of vowels:", count)
