import math

class calculator:
    def __init__(self,number):
        self.number=number
    def square(self):
        return self.number**2
    def cube(harry):
        return harry.number**3
    def square_root(self):
        return math.sqrt(self.number)
num=int(input("enter the number"))
calc=calculator(num)
print(f"{calc.cube()}")
