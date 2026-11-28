#prove whether it is a float variables
print('task1')
a="1.5"
b="10.6"

a=float(a)
b=float(b)
compare=type(a)==type(b)
print(compare)

#check type()after multiplication
print("task 2")
a=10
b=19
c=9.5

multiplication=a*b*c
print(multiplication)
print(type(a))
print(type(b))
print(type(c))
print(type(multiplication))

#convert to boolen
print('task3')
a=10%3
b=20%5

print(a)
print(bool(a))

print(b)
print(bool(b))