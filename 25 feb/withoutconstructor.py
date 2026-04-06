class B:
    def tbase(self,base):
        self.base=base
        

class H(B):
    def theight(self,height):
     self.height=height

class Area(H):
    def cal_area(self):
        area=0.5 * self.base * self.height
        print(area)
        


c=Area()
c.tbase(5)
c.theight(6)
c.cal_area()              
           

