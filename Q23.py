file = open("sample.txt", "w")
file.write("Original text.\n")
file.close()

file = open("sample.txt", "a")
file.write("Text added using append mode.")
file.close()
print("Data appended successfully.")