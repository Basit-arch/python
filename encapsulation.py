# class bank:
#     def __init__(self,balance):
#         self.__balance=balance

#     def display_bal(self):
#         print('the balance is : ',self.__balance)
# obj1=bank(50000)
# print(obj1.__balance)


class jkbank:

    def __init__(self, name, mobile ,address,balance, Mpin,account):
        self._name=name
        self._mobile=mobile
        self._address=address
        self.__balance=balance
        self.__Mpin=Mpin
        self.__account=account
    
    def display_info(self):
        print(f'enter mpin :{self.__Mpin} enter account :{self.__account} show the balance : {self.__balance}')

    def owner_details(self):
        print(f'your name : {self._name} your mobile number :{self._mobile} your address : {self._address}')


print('..........details of customer.........')
customer1=jkbank('faheem',7051077966,'rambagh',50000,1234,25436)

customer1.owner_details()
customer1.display_info()

        
