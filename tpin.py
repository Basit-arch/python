class BankAccount:

    def __init__(self, name, balance ,tpin):
        self.name = name
        self.__balance = balance
        self.__tpin= tpin



    def deposit(self, amount):
        pin=int(input('enter your Tpin :  '))
        if pin==self.__tpin:

                                                    
           if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")

           else:
               print("Invalid deposit amount!")
        else:
            print("Wrong TPIN!")

    def withdraw(self, amount):
        pin=int(input('enter your Tpin :  '))
        if pin==self.__tpin:
    
          if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")

          else:
            print("Insufficient balance or invalid amount!")
        else:
             print("Wrong TPIN!")

    def check_balance(self):
        pin=int(input('enter your Tpin :  '))
        if pin==self.__tpin:

          print("Current Balance:", self.__balance)

        else:
            print("Wrong TPIN!")


account1 = BankAccount("Ayaan", 50000 ,2915)

account1.check_balance()

account1.deposit(10000)

account1.withdraw(15000)

account1.check_balance()
