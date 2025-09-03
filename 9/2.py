class Animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        print("animal is eating")
class Pets(Animal):
    def __init__(self,name):
        super().__init__(name)
    def play(self):
        print("Pets is playing")
class dog(Pets):
    def __init__(self,name):
        super().__init__(name)
    def bark(self):
        print("dog is barking")
d=dog("khushi")
print(d.bark())
