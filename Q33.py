file = open("sample.txt", "w")
file.write("Python 123! File @ 45.")
file.close()

file = open("sample.txt", "r")
data = file.read()
digits = 0
special = 0
for char in data:
    if char.isdigit():
        digits += 1
    elif not char.isalnum() and not char.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
file.close()