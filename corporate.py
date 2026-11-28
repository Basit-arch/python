print(",,,,,,,,,,,,,,,,,,,,KEY SKILLS,,,,,,,,,,,,,,,,,,,,,,")
PROJECTS=int(input("enter your projects :  "))
PYTHON=input("have you completed your python (enter yes or no):  ").lower()
YOE=int(input("enter your year of experience :  "))

if (PROJECTS > 5 and PYTHON == "yes") or (PYTHON == "yes" and YOE >= 5 and YOE <= 9):
    
    print("yes you are selected welcome!")
else:
    print("no your are  not selected")