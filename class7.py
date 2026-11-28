#logical operators
is_ssb_qualified=True
is_mock_qaulified=True
is_12th_marks_above_70=False
result=is_ssb_qualified and is_mock_qaulified and is_12th_marks_above_70

print(result)

projects=int(input ('enter number of project done='))
P=projects>=8
skills=int(input('enter skills having='))
s=skills>=4
year_of_exp=(input('enter year of experience having='))
y=year_of_exp>=3
print(P or s or y)


