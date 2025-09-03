import random
choices=["snake","water","gun"]
user=input("enter your choice")
computer=random.choice(choices)
print(computer)
if user=="snake" and computer=="water":
    print("user win")
elif user== "gun" and computer == "snake":
    print("user win")
elif user=="water" and computer=="snake":
    print("computer win")
elif user=="snake" and computer == "gun":
    print("computer win")
elif user=="gun" and computer == "water":
    print("computer win")
elif user=="water" and computer == "gun":
    print("user win")
else:
    print("draw")
    
