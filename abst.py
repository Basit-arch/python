from abc import ABC,abstractmethod 
 
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass
          
class SBI_ATM(ABC):
    def withdraw(self):
        print('withdrawal is successfully')
obj1=SBI_ATM()
obj1.withdraw()

class payment(ABC):
    @abstractmethod
    def pay(self , amount):
        pass
    @ abstractmethod
    def refund(self ,amount):
        pass

class phonepe(payment):
    def pay(self, amount):
        print(f' the amount  in phonepe : {amount} paid  successfully ')
    def refund(self , amount):
        print(f' the amount in phonepe : {amount} refunded successfully  ')

p1=phonepe()
p1.pay(10000)
p1.refund(5000)
