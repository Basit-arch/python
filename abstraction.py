from abc import ABC, abstractmethod

class ATM (ABC):
   
    def  __init__ (self , name ,address):
        self.name=name
        self.address=address

    def details(self):
        print('name:', self.name)
        print('Address:', self.address)

    @abstractmethod
    def pay(self , amount):
        pass

class payment(ATM):
    def pay(self ,amount):

        add=amount * 20/100
        discount=amount * 10/100

        total= amount + add -discount

        print('original amount :', amount)
        print('add :', add)
        print('discount :',discount)
        print('total amount :',total)

obj=payment('Basit','iddgah')
obj.details()
obj.pay(100000)


