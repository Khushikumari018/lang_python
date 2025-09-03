import random
computer = random.randint(1,100)
user=int(input("guess a number"))
count=1
while 1:
    if computer>user:
        print("number should be greater")
    elif user>computer:
        print("number should be less")
    else:
        print("correct number")
        print(count)
        break
    user=int(input("guess a number"))
    count=count+1