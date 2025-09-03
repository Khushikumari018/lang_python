class new:
    a=3
    @staticmethod
    def greet():
        print("Hello")
new1=new()
new1.a=0
print(new1.a)
print(new.a)
print(new.greet())
print(new1.greet())