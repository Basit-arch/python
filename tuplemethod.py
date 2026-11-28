#count()
t1=(20,30,20,40,20)
print(t1.count(20))
print(t1.index(40))

a=(10,20,30,40)
b=list(a)
print(b)
b.append(999)
print(b)
c=tuple(b)
print(c)

a=(10,20,30)
b=(70,88,100)
add=a+b
print(add)

a=("m","a","d","a","m")
b=list(a)
print(b)
c="".join(b)
print(c)
d=c[::-1]

print("it is palydrom or not:",c==d)
