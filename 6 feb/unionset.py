s1={"sunday","monday","tuesday"}
s2={"friday","thursday","wednesday"}
print(s1.union(s2))
print(s1|s2)

s1={"sunday","monday","tuesday"}
s2={"friday","thursday","monday"}
print(s1.intersection(s2))
print(s1&s2)

s1={"sunday","monday","tuesday"}
s2={"friday","thursday","monday"}
print(s1.difference(s2))
print(s1-s2)
