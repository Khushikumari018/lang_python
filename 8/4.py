class Train:
    def __init__(self,name,fare,seats):
        self.name=name
        self.fare=fare
        self.seats=seats
    def booking(self):
        if self.seats>0:
            print(f"train booked and your seat number is {self.seats}")
            self.seats-=1
        else:
            print("train is fulled")
    def status(self):
        print(self.name)
        print(self.seats)
    def fare(self):
        print(self.fare)
train=Train("Rajdhani Express",789,678)
print(train.booking())