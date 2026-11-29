print('...............mini login system..............')
i=1
cp='basu'
while i <=3:
    passcode=input('enter the passcode to login :   ')

    if passcode==cp:
        print('login successfully')
        break
    else :
        print('wrong passcode entered!!!!!!')
    i+=1
else:
    print('password entering limit exceed try again after 24 hrs')

