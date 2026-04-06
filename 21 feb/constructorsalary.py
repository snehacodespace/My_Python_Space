class emp1:
    def __init__(self,salary):
        self.salary=salary

    def display(self):
         print("emp1 salary is :" , self.salary) 

    

class emp2:
    def __init__(self,bonus):
        self.bonus=bonus
    def display(self):
        print("emp2 salary is :" ,self.bonus)    

c1=emp1(18000)
c2=emp2(500)
c1.display()
c2.display()
