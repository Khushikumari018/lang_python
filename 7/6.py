with open("./7/khushi.txt", "r") as f:
    content=f.read()
if "python" in content:
    print("yes")
else:
    print("no")