employee_salary=float(input("Enter salary: "))
num=int(input("Enter number of year: "))

if num>=10:
 bonus=employee_salary*0.25
elif num>=5:
 bonus=employee_salary*0.15
elif num>=1:
 bonus=employee_salary*0.05

else:
 bonus=0

print(f"Bonus:{bonus: .2f}")