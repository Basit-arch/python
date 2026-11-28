#Find the largest number between three numbers 
# and use nested if with else,
#  WOP to check whether give string is  or not,
#  use if else
print('...................FIND LARGEST NUMBER....................')
Num1=int(input('enter first number :  '))
Num2=int(input('enter second number:  '))
Num3=int(input('enter third number :  '))
if Num1 > Num2:
    if Num1 > Num3:
        print('largest number is:',Num1)
    else:
        print('largest number is:',Num3)
else:
    if Num2 > Num3 :
        print('largest number :' ,Num2)
    else:
        print("Largest number :",Num3)

Largest_Number=max(Num1 , Num2 ,Num3)

if str(Largest_Number)==str(Largest_Number) [::-1]:
      print('Yes, it is palindrome')
else:
    print('No,it is not Palindrome')