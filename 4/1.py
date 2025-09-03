first=int(input("enter the first number"))
second=int(input("enter the second number"))
third=int(input("enter the third number"))
fourth=int(input("enter the fourth number"))
if (first>second):
    if(first>third):
        if(first>fourth):
            print(first)
        else:
            print(fourth)
    else:
        if(third>fourth):
            print(third)
        else:
            print(fourth)
else:
    if(second>third):
        if(second>fourth):
            print(second)
        else:
            print(fourth)
    else:
        if(third>fourth):
            print(third)
        else:
            print(fourth)