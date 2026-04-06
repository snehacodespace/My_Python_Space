l1=[]
n=int(input("Enter how many elements you want to enter in the list :"))
for i in range(0,n):
    l1.append(int(input("enter any element :")))

print(l1)

l2=[]
for i in l1:
    if(i%2==0):
        l2.append(i)
print(l2)

    

    

