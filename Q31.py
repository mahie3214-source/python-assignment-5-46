file = open("sample.txt", "w")
file.write("Education is important.")
file.close()

file = open("sample.txt", "r")
data = file.read()
vowels = "aeiouAEIOU"
count = 0
for char in data:
    if char in vowels:
        count += 1
print("Number of vowels:", count)
file.close()