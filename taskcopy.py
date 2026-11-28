#shallow copy
l1=[1,2,3,[4,5,6]]
l2=l1.copy()
l2[3].append(11)
print(l1,l2)

l1=[1,2,3,[4,5,6]]
l2=l1.copy()
l2.append(33)
print(l1,l2)

import copy
l1=[1,2,3,[4,5,6]]
l2=copy.deepcopy(l1)
l2[3].append(99)
print(l1)
print(l2)


#nested loops

for i in range(0 ,4):
    print('student:',i)
    for j in range(1 ,6):
        print('notebook:', j)



    #task .............
    for i in range (1 , 6):
        for j in range(0 , 5):
    
         print('*',end=',') 
    print()