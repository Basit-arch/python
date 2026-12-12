# class dog:
#     def sound (self):
#         print('bark')
# class cat:
#     def sound (self):
#         print('meoww')
# class crow:
#     def sound (self):
#         print('crew crew')

# dog=dog()
# cat=cat()
# crow=crow()


# def access_sound(As):
#     As.sound()


# access_sound(dog)
# access_sound(cat)
# access_sound(crow)

# Polymorphism – Same interface, different behaviour
class credit:
    def make_transaction(self ,amount):
        print('credit transaction amount:',amount)

class debit:
    def make_transaction(self ,amount):
        print('debit transaction amount:',amount)


def access_transaction(t,amt):
    t.make_transaction(amt)

credit=credit()
debit=debit()
access_transaction(credit ,2000)
access_transaction(debit ,1000)