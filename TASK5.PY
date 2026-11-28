projects=int(input ('enter number of project done='))
p=projects>=8
skills=int(input('enter skills having='))
s=skills>=4
year_of_exp=int(input('enter year of experience having='))
y=year_of_exp>=3
print(p or s or y)
