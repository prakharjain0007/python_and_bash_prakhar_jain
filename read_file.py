# "r" opens the file for reading; run write_file.py first
with open("sample.txt", "r") as file:
    content = file.read()

print(content)
