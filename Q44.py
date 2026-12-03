import os

filename = "delete_me.txt"
file = open(filename, "w")
file.write("This file will be deleted.")
file.close()

if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully.")