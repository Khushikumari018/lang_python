class complex:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag
    def __add__(self,other):
        return complex(self.real+other.real,self.imag+other.imag)
    def __mul__(self,other):
        real_part=self.real*other.real-self.imag*other.imag
        imag_part=self.real*other.imag+self.imag*other.real
        return complex(real_part,imag_part)
    def __str__(self):
        return f"{self.real}+{self.imag}i"
c1=complex(3,2)
c2=complex(1,7)
print(c1)
print(c2)
c3=c1+c2
c4=c1*c2
print("addition",c3)
print("Multiplication",c4)