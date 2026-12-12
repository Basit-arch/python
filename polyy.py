#method overloadding:
class total1:
    def calculate(self,*args):
        return sum(args)

class total2:
    def calculate(self ,*args):
        return sum(args)

class total3:
    def calculate(self ,*args):
        return sum(args)

obj1=total1()
print(obj1.calculate(70 ,79 ,80))

obj2=total2()
print(obj2.calculate(55 ,43 ,34,56))

obj3=total3()
print(obj3.calculate(23 ,56 ,34,65,43,24,67,98))

#task2 method overriding

class parent:
    def sound(self):
        print('parent class')
        

class child(parent):
   def sound (self):
       print('child class')
   pass
        

obj1=child()
obj1.sound()
obj2=parent()
obj2.sound()