class home_design:
    def __init__(self ,area ,rooms ,base):
        self.area=area
        self.rooms=rooms
        self.base=base

    def displayarea(self):
        print(f'the area of home is :{ self.area} ')

    def displayrooms(self):
        print(f'the rooms of home is :{self.rooms}') 

    def displaybase(self):
        print(f'the base of home is :{self.base}')

print('.....design of home.....')

two_storey=home_design('1500sq ft','8', 'stone')
two_storey.displayarea()
two_storey.displayrooms()
two_storey.displaybase()