#write a program to find the series in dictionary.
#1-10
print('..............task1............')
num={1:1,
      2:8,
      3:27,
      4:64,
    }
for i in range(5,11):
  num[i] = i**3
print(num)

#task 2
print('...........task2...........')

l1=[1,2,3,[4,5,6]]
print(l1[0])
print(l1[1])
print(l1[2])

for i in l1[3]:
  print (i)