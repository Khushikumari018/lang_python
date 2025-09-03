try:
    a=int(input("enter numerator (a):"))
    b=int(input("enter denominator (b):"))
    result = a/b
    print(result)
except ZeroDivisionError:
    print("infinite")