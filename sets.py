set1={22,55,66,22}
l1=list(set1)
l1.sort()
print(l1)
a=set(l1)
print(a)


a={70,88,90}
a.add(79)
print(a)
a.update([88,111,65])
print(a)

#remove
set_of_name={"basit","rizwaan","faheeem"}
set_of_name.remove('rizwaan')
print(set_of_name)

#clear
set_of_name.clear()
print(set_of_name)

#del
del set_of_name
print()
#A union b
a={1,2,3}
b={2,3,4,5,6}
c={4,6,5,6,7,8}
d=a|b|c
print(d)

a={1,2,3}
b={2,3,4,5,6}
c=b.difference(a)
print(c)

a={1,2,3}
b=a.pop()
print(b)
