#upper case
a='rizwaaan'
b=a.upper()
print(b)

#lower case
a="BASIT"
b=a.lower()
print(b)

#title case
str1='my name is basit manzoor'
str2=str1.title()
print(str2)

#swapcase
a="i live in srinagar"
b=a.swapcase()
print(b)

#str splitting
sentences='i am learning python we have completed half syallbus'
split=sentences.split()
print(split)

#join()
list1=['i','am','learning','python']
str3=' '.join(list1)
print(str3)


sen='i am learning python and we are not able to understand it'
splits=sen.split()
a=splits[0]+" "+splits[1]+" "+splits[2].upper()+" "+splits[3]+" "+splits[4]+" "+splits[5]+" "+splits[6]+" "+splits[7]+" "+splits[8]+" "+splits[9]+" "+splits[10]+" "+splits[11].upper()
print(a)
