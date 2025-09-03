class C:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def magnitude(self):
        return (self.x**2+self.y**2)**0.5
class D(C):
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z=z
    def magnitude(self):
        return (self.x**2+self.y**2+self.z**2)**0.5
d=D(2,3,4)
print(d.magnitude())
    