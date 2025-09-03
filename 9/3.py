class Employee:
    def __init__(self,salary,increment):
        self.salary=salary
        self.increment=increment
    @property
    def Increment(self):
        return self.salary
    @Increment.setter
    def Increment(self,value):
        self.salary=self.salary+value
e=Employee(5000,300)
e.Increment=e.increment
print(e.Increment)


    