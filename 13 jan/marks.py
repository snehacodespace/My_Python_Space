actual_fees=10000
days=7
if(days>=1 and days<=5):
    fine=0
    total_fees=actual_fees+fine
    print(total_fees)
elif(days>=6 and days<=10):
    fine=(days-5*10)
    total_fees=actual_fees+fine
    print(total_fees)
elif(days>=11 and days<=20):
    fine=(days-5*20)
    total_fees=actual_fees+fine
    print(total_fees)
else:
    fine=days*50
total_fees=actual_fees+fine
print("fine")
print("total_fees")
