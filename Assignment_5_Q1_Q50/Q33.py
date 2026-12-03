with open("sample.txt", "r") as file:
    data = file.read()
digits = 0
special = 0
for character in data:
    if character.isdigit():
        digits += 1
    elif not character.isalnum() and not character.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
