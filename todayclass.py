print('...................email and passcode................')
email=input("enter your email : ")
if email=='admin123@gmail.com':
    passcode=input('enter your passcode : ')
    if passcode=="D1696":
        print("logging in successfull...")
    else:
        print('!!!!!!passcode_invalid!!!!!')
else:
    print("!!!!!email_invalid!!!!")


print("..............Apply for driving license.............")
age=int(input("enter your age :  "))
if age >=18 and age<=40 :
    appstatus=input("You age should be atleast 18 yrs above :  ").lower()
    if appstatus=="yes":
        (print("yes,you are eligible for the driving license"))
    else:
        print("No, your are not eligible for DL")    
else:
    print("Sorry, you are not 18yrs ")
    

