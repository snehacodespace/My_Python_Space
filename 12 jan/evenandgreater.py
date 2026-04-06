num=14
if(num%2==0 and num>12):
    print("it is even and greater than 12")
else:
    print("not even and not greater than 12")
    
print("*******VOWEL GAME*******")
alpha=input("enter any character \n")

if(alpha=="a" or alpha=="e" or alpha=="i" or alpha=="o" or alpha=="u" or alpha=="A" or alpha=="E" or alpha=="I" or alpha=="O" or alpha=="U"):
    print("vowel")
elif(alpha>='0' and alpha<='9'):
    print("digit")
else:
    print("consonant")

    
