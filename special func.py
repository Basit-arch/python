# def hello():
#     print('hello')

# def countdown(n):
#     if n==100:
#         return ''
#     print(n)
#     countdown(n+2)

# countdown(4)


def task(n,i):
    if i==11:
        return ''
    print(n ,'*', i ,'=',n*i)
    task(n,i+1)

task(3,1)


