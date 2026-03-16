#Electricity Bill Calculation in Kwh
electricity_usage=float(input("Enter electricity_usage: "))

if electricity_usage<=100:
    bill=electricity_usage*0.10
elif electricity_usage<=300:
    bill=electricity_usage*0.15
else:
    bill=electricity_usage*0.20


print(f"Total_cost: ${bill:.2f}") 
    