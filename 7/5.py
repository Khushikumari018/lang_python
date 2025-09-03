# List of words to be censored
censored_words = ["donkey", "stupid", "fool"]  # Add any words you want

# Open the file in read mode and read its content
with open("./7/file.txt", "r") as f:
    content = f.read()

# Replace each word in the list with ######
for word in censored_words:
    content = content.replace(word, "######")

# Write the updated content back into the same file
with open("./7/file.txt", "w") as f:
    f.write(content)

print("Censored words have been replaced with ######")