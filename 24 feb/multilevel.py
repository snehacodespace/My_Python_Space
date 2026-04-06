class B:
    def __init__(self,base):
        self.base=base
        

class H(B):
    def __init__(self,base,height):
     B.__init__(self,base)
     self.height=height

class Area(H):
    def cal_area(self):
        area=0.5 * self.base * self.height
        print(area)
        


c=Area(5,6)
c.cal_area()              
