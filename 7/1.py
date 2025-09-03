# import os
# print("Current working directory:", os.getcwd())
with open("./7/poems.txt", "r") as f:
    content = f.read()
if "twinkle" in content.lower():
    print("twinkle found")
else:
    print("twinkle not found")