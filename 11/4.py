from functools import reduce
numbers=[12,45,7,89,34,67]
maximum = reduce(lambda a, b:a if a>b else b, numbers)
print(maximum)