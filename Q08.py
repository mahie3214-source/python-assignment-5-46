file = open("sample.txt", "w")
file.write("Python is easy to learn")
file.close()

file = open("sample.txt", "r")
data = file.read()
print("Total words:", len(data.split()))
file.close()