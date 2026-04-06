class e1:
    def __init__(self,salary):
        self.salary=salary
        

class e2(e1):
    def __init__(self,salary,bonus):
     e1.__init__(self,salary) 
     self.bonus=bonus

class total(e2):
    def cal_total(self):
        total=self.salary + self.bonus
        print(total)
        


e=total(18000,500)
e.cal_total()              