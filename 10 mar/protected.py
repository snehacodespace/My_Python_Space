class car:
    def __init__(self,brand):
        self._brand=brand

class car1(car):
    
        def show (self):
            print(self._brand)

c=car1("tesla")
c.show()            




        



