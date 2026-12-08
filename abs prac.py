from abc import ABC,abstractmethod

class SM(ABC     ):
    def __init__(self ,Name , address ,balance ):
        self.Name=Name
        self.address=address
        self.balance=balance

    def details(self):
        print('name:',self.Name)
        print('Address',self.address)
        print('balance:',self.balance)

    def deposit(self, amount):
         
        if amount>0:
            self.balance+=amount
            print('deposited amount:', amount)
            print('Available balance', self.balance)

    def withdrawal(self ,amount ):
        if amount > 0 and self.balance>=amount:
            self.balance-=amount
            print('withdrawal amount :', amount)
            print('Available balance :' ,self.balance)

        else:
            print('Insufficient Balance!')

    @ abstractmethod
    def pay(self ,amount):
        pass

class payment(SM):
    def pay(self ,amount):
        extra = amount * 20 / 100
        discount = amount * 10 / 100
        total = amount + extra - discount

        if total <= self.balance:
            self.balance -= total
            print('Payment Amount:', amount)
            print('Extra 20%:', extra)
            print('Discount 10%:', discount)
            print('Total Payment:', total)
            print('Available Balance:', self.balance)
        else:
            print('Insufficient Balance!')

print('STATEMEMT OF MUMINS BANK ACCOUNT')

object1=payment('Mumin Farooque','hyderpora',100000)
object1.details()
object1.deposit(30000)
object1.withdrawal(10000)
object1.pay(2000)



        