num = int(input("Ek number daaliye: "))
if(num % 2 == 0):
    # Even number - Triangle ka area nikaalo
    print(num," ek EVEN number hai")
    base =int(input("Triangle ka base daaliye: "))
    height =int(input("Triangle ki height daaliye: "))
    area = 0.5 *base *height
    print("area of triangle",(area))   
else:
    # Odd number - Rectangle ka perimeter nikaalo
    print(num,"ek ODD number hai")
    length = (input("Rectangle ki length daaliye: "))
    breadth = (input("Rectangle ki breadth daaliye: "))
    perimeter = 2*(length + breadth)
    print("perimeter of rectangle is",(perimeter))


