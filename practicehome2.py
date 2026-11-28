#Level 1 – Basic Type Casting
# Convert integer 50 into float and print its type.
num=50
num1=float(num)
print(num1)
print(type(num1))

# Convert float 25.89 into integer and print its type.
num2=25.89
num3=int(num2)
print(num3)
print(type(num3))

#Convert string "100" into integer and print its type.
a="100"
b=int(a)
print(b)
print(type(b))

# Convert integer 500 into string and print its type.
num4=500
num5=str(num4)
print(num5)
print(type(num5))

# Convert string "45.5" into float and print its type.
a="45.5"
b=float(a)
print(b)
print(type(b))

#Level 2 – List, Tuple and Boolean
#Q6. Convert this string into a tuple containing individual characters.
text="hello"
b=tuple(text)
print(b)
print(type(b))

#Q7. Convert this list into a tuple.
numbers = [10, 20, 30, 40]
t1=tuple(numbers)
print(t1)
print(type(t1))

#Q8. Convert this tuple into a list.
data = (1, 2, 3, 4)
l1=list(data)
print(l1)
print(type(l1))

#Q9. Convert 0 and 1 into Boolean values.
num=0,1
b1=bool(num)
print(b1)
print(type(b1))

#Q10. Convert an empty string "" into Boolean and print its type.
e1=""
b2=bool(e1)
print(b2)
print(type(b2))

#Q11. Take two numbers from the user as input and calculate their sum.
#Remember to use type casting.
n1=int(input('enter the first number:'))
n2=int(input('enter the second number:'))
sum=n1+n2
print(sum)
print(type(sum))

#Q12. Convert "25" into integer and multiply it by 4.py
s1="25"
i1=int(s1)
print(i1)
print(type(i1))
multi=i1*4
print(multi)
print(type(multi))

#Q13. Convert 45.67 into integer, then convert the result into string.
num=45.67
num1=int(num)
print(type(num1))
s1=str(num1)
print(s1)
print(type(s1))