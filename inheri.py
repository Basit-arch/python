#.................single inheritance....................

class parent:
    def deeep_thinker(self):
        print('he is very deep thinker')
class child(parent):
    def cricketer(self):
        print("he is a sports person")

print('Q1................inheritance to child..........')


c=child()
c.deeep_thinker()
c.cricketer()


#..................multiple inheritances..............

class father:
    def high_iQ(self):
        print ('heavy IQ')

class mother:
    def blue_eyes (self):
        print ('blue eyes hipotise')
class child (father,mother):
    def fighter(self):
        print('MMA FIGHTER')

print('Q2................inheritance to child..........')

c1=child()
c1.high_iQ()
c1.blue_eyes()
c1.fighter()


#..........multi level einheritance ................
class Grandfather:

    def house(self):
        print('Grandfather has a house')


class Father(Grandfather):

    def car(self):
        print('Father has a car')


class Child(Father):

    def bike(self):
        print('Child has a bike')

print('Q3................inheritance to child..........')
c1 = Child()

c1.house()
c1.car()
c1.bike()

#............hierarchical inheritance.............
class Father:

    def house(self):
        print('Father has a house')


class Son(Father):

    def bike(self):
        print('Son has a bike')


class Daughter(Father):

    def car(self):
        print('Daughter has a car')

print('Q4................inheritance to child..........')

s1 = Son()
d1 = Daughter()

s1.house()
s1.bike()

d1.house()
d1.car()

#............hybrid inheritance.............
class Father:

    def house(self):
        print('Father has a house')


class Son(Father):

    def car(self):
        print('Son has a car')


class Mother:

    def eyes(self):
        print('Mother has blue eyes')


class Child(Mother, Son):

    def laptop(self):
        print('Child has a laptop')

print('Q5................inheritance to child................')

c1 = Child()
c1.house()
c1.car()
c1.eyes()
c1.laptop()