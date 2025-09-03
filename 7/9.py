file1 = "./7/file1.txt"  # replace with your first file name
file2 = "./7/file2.txt"  # replace with your second file name

try:
    with open(file1, "r") as f1, open(file2, "r") as f2:
        content1 = f1.read()
        content2 = f2.read()

    if content1 == content2:
        print("The files are identical.")
    else:
        print("The files are different.")

except FileNotFoundError as e:
    print(f"Error: {e}")