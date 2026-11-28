# Recursion se 1 se 20 tak numbers print karo.
# Recursion se 20 se 1 tak reverse counting karo.
# Kisi number ka multiplication table print karo.
# 1 se N tak numbers ka sum calculate karo.
# Kisi number ka factorial calculate karo.

def countdown(n):
    if n==21:
        return ''
    print(n)
    countdown(n+1)

countdown(1)


print('Q2.......Recursion se 20 se 1 tak reverse counting karo.......')

def  countdown(n):
    if n==0:       # Base Case
        return ''
    print(n)
    countdown(n-1)  # Recursive Case

countdown(20)

print('...........Kisi number ka multiplication table print karo.........')

def multiply(n ,i):
    if i==11:
        return ' '
    print(n ,'*', i, '=',(n*i)) 
    multiply(n,i+1)

multiply(4 ,1)

print('......... 1 se N tak numbers ka sum calculate karo..........')
def sum(n):
    if n==11:
        return 0
    return(n)+sum(n+1)
print(sum(1))

print('......Kisi number ka factorial calculate karo..........')

def factorial(n):
    if n==0:
        return 1
    return(n) * factorial(n-1)
print(factorial(9))


print('!!!Kisi number ke digits ka sum recursion se calculate karo.!!!')

def num(n):
    if n==0:
        return 0
    return(n%10)+ num(n//10)

print(num(123456))