
# Q1. 1 se 10 tak numbers ki list banao using list comprehension.
list=[]
list2=[i for i in range(1,11)]
print(list2)

# Q2. 1 se 20 tak even numbers ki list banao.
num=[]
num1=[i for i in range(1 ,21) if i%2==0]
print(num1)

# Q3. 1 se 20 tak odd numbers ki list banao.
num2=[]
num3=[i for i in range(1 ,21) if i%2!=0]
print(num3)

# Q4. Given list mein se sirf numbers greater than 50 print karo.
list2=[20 ,40,60,70,51]
l1=[i for i in list2 if i>50]
print(l1)

