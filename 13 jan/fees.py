actual_fees=10000
days=8
if(days>0 and days<=5):
    fine=0
    total_fees=actual_fees*fine
    print(total_fees)
elif(days>=5 and days<=10):
    fine=(days-5)*10
elif(days>=10 and days<=15):
    fine=(days-5)*20
    total_fees=actual_fees+fine
    print(total_fees)
else:
    fine=days*50
    total_fees=actual_fees+fine
    print("total_fees")

