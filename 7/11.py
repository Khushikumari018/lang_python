import os

# Program to rename a file

old_name = "./7/oldfile.txt"   # current file name
new_name = "./7/newfile.txt"   # new file name

try:
    os.rename(old_name, new_name)
    print(f"File renamed from '{old_name}' to '{new_name}'.")
except FileNotFoundError:
    print(f"Error: '{old_name}' not found.")
except FileExistsError:
    print(f"Error: {new_name} already exists.")
