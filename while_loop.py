

# sum=0
# for i in range(1 ,11):
#     sum+=i
#     print(i,sum)

# num=1
# for i in range(1 ,5+1):
#     num*=i
# print(num)


# a=0
# b=1
# for i in range(10):
#     sum =a+b
#     print(sum , end=',')
#     a=b
#     b=sum

i=0
a=0
b=1
while i<11:
    sum=a+b
    print(sum , end=', ')
    a=b
    b=sum
    i+=1