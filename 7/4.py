with open("./7/file.txt", "r") as f:
    content = f.read()
    content = content.replace("donkey","######")
with open("./7/file.txt", "w") as f:
    f.write(content)
print("all donkey have been updated with ######")
