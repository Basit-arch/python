student={
    'name':'Basit',
    'roll_no':7,
    'marks':80,}
N1=str(input('enter the name :   '))
if N1==student['name']:
    print(student.get('marks'))
else:
    print("YOU ENTERED A WRONG INPUT!!!!!")
    

