with open("./7/khushi.txt", "r") as f:
    lines=f.readlines()
for i,line in enumerate(lines,start=1):
    if "python" in line.lower():
        print(f"python found at line {i}:{line.strip()}")
