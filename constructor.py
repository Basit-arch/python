# class home_design:
#     def __init__(self ,area ,rooms ,base):
#         self.area=area
#         self.rooms=rooms
#         self.base=base

#     def displayarea(self):
#         print(f'the area of home is :{ self.area} ')

#     def displayrooms(self):
#         print(f'the rooms of home is :{self.rooms}') 

#     def displaybase(self):
#         print(f'the base of home is :{self.base}')

# print('.....design of home.....')

# two_storey=home_design('1500sq ft','8', 'stone')
# two_storey.displayarea()
# two_storey.displayrooms()
# two_storey.displaybase()

# class total_salary:
#     def __init__(self,name, dept ,sal, bonus):
#         self.name=name
#         self.dept=dept
#         self.sal=sal
#         self.bonus=bonus

#     def cal_total_sal(self):
#         print(f'the total sal is :{self.sal+self.bonus}')

#     def display_details(self):
#         print(f'name :{self.name}')
#         print(f'dept :{self.dept}')


# print('.......DETAILS OF EMPLOYEES......')
# basit=total_salary('BASIT MANZOOR','FINANCE', 50000,1000)
# basit.cal_total_sal()
# basit.display_details()

class students_academics():
    def __init__ (self ,name ,address,rollno,marks , percentage):
        self.name=name
        self.address=address
        self.rollno=rollno
        self.marks=marks  
        self.percentage=percentage
  

    def details(self):
        print(f'my name is :{self.name} address :{  self.address }')

    def acadmics(self):
        print(f'the students: {self.rollno} the marks: {self.marks} percentage: {self.percentage}%')

print('.........info of students...........')
total=70+75+86+94+57
percentage =(total/500)*100
Basit=students_academics('basit manzoor','idgah srinagar',2915, total,percentage )
Basit.details()
Basit.acadmics()