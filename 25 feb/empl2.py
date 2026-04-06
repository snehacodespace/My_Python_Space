class emp1:
    def msalary(self,salary):
        self.salary=salary
        

class emp2(emp1):
    def mbonus(self,bonus):
     self.bonus=bonus

class total(emp2):
    def cal_total(self):
        total=self.salary + self.bonus
        print(total)
        


c=total()
c.msalary(18000)
c.mbonus(500)
c.cal_total()              