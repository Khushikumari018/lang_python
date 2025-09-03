filenames=["./10/1.txt","./10/2.txt","./10//3.txt"]
for fname in filenames:
    try:
        with open(fname,"r") as f:
            print(f"Opened {fname} successfully!")
    except FileNotFoundError:
        print(f"file {fname} is not present")