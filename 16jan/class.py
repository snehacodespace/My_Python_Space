a=int(input("hindi"))
b=int(input("science"))
c=int(input("english"))
d=int(input("maths"))
e=int(input("computer"))
total_marks=a+b+c+d+e
print("total marks obtained",total_marks)
percentage=(total_marks/500)*100
print("total percentage:",percentage)
if("percentage>70"):
    print("proceed to the next class")
else:
    print("try again")




