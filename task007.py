#task .............
for i in range (1 , 10):
    for j in range(1 ,i+1):
        print('*',end='') 
    print()


    for i in range (1 , 11):
        for j in range(11 - i):
            print(' ' ,end ='')
        for k in range (i*2-1):
            print('*' ,end ='')
        print()

