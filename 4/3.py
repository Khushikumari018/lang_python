def is_spam(comment):
    spam_keywords = ["make a lot of money","buy now","subscribe this","click this"]
    for keyword in spam_keywords:
        if keyword.lower() in comment.lower():
            return True
comment=input("enter a comment")
if is_spam(comment):
    print("This is a span comment")
else:
    print("This is not a spam comment")