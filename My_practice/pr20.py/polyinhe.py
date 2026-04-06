class Bird:
    def fly(self):
        print("Bird can fly")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow can fly")

class Ostrich(Bird):
    def fly(self):
        print("Ostrich cannot fly")

b1 = Sparrow()
b2 = Ostrich()

b1.fly()
b2.fly()