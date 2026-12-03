file = open("sample.txt", "w")
file.write("Python programming is interesting")
file.close()

file = open("sample.txt", "r")
words = file.read().split()
longest = max(words, key=len)
print("Longest word:", longest)
file.close()