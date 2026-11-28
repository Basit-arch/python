print("...............MINI CALCULATOR...............")
num1=int(input("enter first number :   "))
num2=int(input("enter second number :  "))
Op=input("enter the operator :    ")

if Op== "+" :
    print('result=', num1 + num2 )
elif Op=="-" :
    result=num1 - num2
    print('result=', result)
elif Op=="*" :
    print('result=', num1 * num2 )
elif Op=="%" :
    print('result=' , num1 % num2 )
elif Op=="/" :
    print('result=' , num1 / num2 )
elif Op=="//" :
    print('result=' , num1 // num2 )

else:
    print("!!!!INVALID OPERATOR!!!!")

