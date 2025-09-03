# Program to wipe out the content of a file

filename = "./7/sample.txt"   # replace with your file name

with open(filename, "w") as f:
    pass   # opening in "w" mode automatically clears the file

print(f"All contents of '{filename}' have been wiped out.")