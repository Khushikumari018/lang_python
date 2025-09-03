n = int(input("enter a number"))
def func(n):
    if n==1:
      return 1
    return n+func(n-1)
    
a = func(n)
print(a)