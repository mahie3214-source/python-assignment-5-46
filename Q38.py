file = open("source.txt", "w")
file.write("python is easy\nfile handling in python")
file.close()

source = open("source.txt", "r")
data = source.read()
source.close()

destination = open("uppercase.txt", "w")
destination.write(data.upper())
destination.close()
print("Converted text:", open("uppercase.txt", "r").read())