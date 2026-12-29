# "w" creates the file, or overwrites it if it exists
with open("sample.txt", "w") as file:
    file.write("Hello, this is my DevOps assignment.\n")
    file.write("I am learning file handling in Python.\n")

print("Data written to sample.txt")
