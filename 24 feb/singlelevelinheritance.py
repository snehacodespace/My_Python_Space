class c1:
    def __init__(self,base,height):
        self.base=base
        self.height=height

class c2(c1):
    def cal_area(self):
        area=0.5*self.base*self.height
        print(area)

c=c2(5,6)
c.cal_area()                

