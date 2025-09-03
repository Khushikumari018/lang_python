template='''Dear <|name|>, you are selected! <|date|>'''
name=input("enter a name")
date=input("enter a date")
letter=template.replace('<|name|>',name).replace('<|date|>',date)
print(letter)