tuple1=(12,10.4,True ,'basit')
print(tuple1[0])
print(tuple1[-4])

tuple2=(35,67,12,34,90)
rev=tuple2[::-1]
print(rev)

tuple2=(35,67,12,34,90)
tuple3=list(tuple2)
tuple3[2]=1111
print(tuple(tuple3))

text='abc'
print(tuple(text))
