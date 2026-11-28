#split() aur indexing use karke sirf learning, python aur day ko uppercase 
# karo. Baaki words lowercase hi rahne chahiye. Output mein spaces bhi 
# honi chahiye.

sen = "i am learning python every day"
splits=sen.split()
a=splits[0]+' '+splits[1]+' '+splits[2].upper()+' '+splits[3].upper()+' '+splits[4]+' '+splits[5].upper()
print(a)

#split() aur indexing use karke PYTHON aur BEGINNERS ko
#lowercase karo aur USEFUL ko uppercase hi rehne do.
#Baaki words ko lowercase karo. Proper spaces ke saath print karo.

sen2 = "PYTHON IS VERY USEFUL FOR BEGINNERS"
splits=sen2.split()
b=splits[0].lower()+' '+splits[1]+' '+splits[2]+' '+splits[3].upper()+' '+splits[4]+' '+splits[5].lower()
print(b)

#LIST OPERATIONS#
#List mein 90 add karo.
# Index 2 par 35 insert karo.. Number 12 remove karo.
#List ko ascending order mein sort karo.
 #Final list print karo.

num1 = [45,12,78,23,56]
num1.append(90)
print(num1)

num2 = [45,12,78,23,56]
num2.insert(1 ,35)
num2.remove(12)
print(num2)

num3 = [45,12,78,23,56]
num3.sort()
print(num3)

#INDEXING AN SLICING#
#Second-largest number nikalo.
#Second-smallest number nikalo.
#Dono ka sum total variable mein store karo
#List ke last 4 elements print karo.

values = [10,20,30,40,50,60,70,80]
values.sort()
num1=values[-2]
num2=values[1]
print('enter second largest number=',num1)
print('enter second smallest number=',num2)
print(num1+num2)

print(values[-4:])

#3:Variables + Arithmetic
#Sabhi prices ka total nikalo.
#Total par 10% discount calculate karo.
#Discount minus karke final_amount nikalo.
#Total, discount aur final amount print karo.

prices = [250,400,150,300]
total_prices=[250+400+150+300]
print(total_prices)

discount=[10/100]
total_dis=1100*10/100
print(total_dis)

final_amount=1100-110
print(final_amount)

print(total_prices , total_dis , final_amount)
