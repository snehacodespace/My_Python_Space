class c1:
    def add(self,a,b):
        return a+b
    
class c2:
    def multi(self,a,b):
        return a*b

class c3(c1,c2):
    def div(self,a,b):
        return a/b        
    
c=c3()    
print (c.add(10,20))
print (c.multi(5,6))
print (c.div(45,9))
    
    