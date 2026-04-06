from abc import ABC, abstractmethod
class car (ABC):
    @abstractmethod
    def mileage (self):
        pass

class bmw(car):
    def mileage(self):
        print("50 kmph")

class audi(car):
    def mileage(self):
        print("60 kmph")  

class nano(car):
    def mileage(self):
        print("70 kmph")      

b=bmw()
b.mileage()
a=audi()
a.mileage()
n=nano()
n.mileage()                

        