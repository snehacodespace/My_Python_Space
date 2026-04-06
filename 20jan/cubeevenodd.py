sum1=0
sum2=0
for i in range(1,101):
    if(i%2==0):
        sum1=sum1+i*i
    else:
        sum2=sum2+i*i*i
print("the sum of squares of all the even numbers:" ,sum1)
print("the sum of cube of all the odd numbers:" ,sum2)
