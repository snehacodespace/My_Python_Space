class car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def display(self):
        print(self.brand,self.model)

class car2(car):
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def display(self):
        print(self.brand,self.model)

c=car("audi","A3")
c.display()
c=car2("nano","A5")
c.display()        

