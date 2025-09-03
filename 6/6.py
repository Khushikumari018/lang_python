def remove_strip(lst,word):
    return [item.strip() for item in lst if item.strip()!=word]
words=[" apple ","banana","grape","apple ","mango"]
result = remove_strip(words,"apple")
print(result)