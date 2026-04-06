def bly(n1,n2):
    
    
    for i in range(n1,n2):
     if (n1%2==0) :
      print(i)
    print(bly(1,11))  

def bly(n1,n2):   
 sum=0
 for i in range(n1,n2):
     if (i%2==0) :
      sum=sum+i
      print(sum)
print(bly(1,11))    
