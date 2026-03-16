#Three side triangle calculation
sides1=int(input("Enter sides 1:"))
side2=int(input("enter side 2:"))
side3=int(input("enter side 3:"))

if sides1==side2==side3:
    print(f"An equilateral triangle")
elif sides1==side2 or side2==side3 or sides1==side3:
    print(f"An isosceles triangle")
else:
    print(f"A scalene triangle")

    
