#indexing errors
list1=[1,2,3]
# l=list1[3]

try:
    l=list1[3]
    print(l)
except IndexError as e:
    print('i got this error',e)
      
#nameerrors


try:
    print(age)
except NameError as e:
    print(e)
