actual_amount=10000
days=55
if(days>0 and days<=30):
    interest=0
    total_amount=actual_amount+interest
    print(total_amount)
elif(days>=31 and days<=50):
    interest=actual_amount*0.1
    total_amount=actual_amount+interest
    print(total_amount)
elif(days>=51 and days<=70):
    interest=actual_amount*0.2
    total_amount=actual_amount+interest
    print(total_amount)