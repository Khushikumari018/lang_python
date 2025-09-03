class programmer:
    company="Microsoft"
    # class attributes
    def __init__(self,name,salary,position):
        self.name=name
        self.salary=salary
        self.position=position
    def show(self):
        print(self.name)
        print(self.salary)
        print(self.position)
p1 = programmer("khushi","35000","Software Developer")
p1.show()
