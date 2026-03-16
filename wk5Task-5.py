vehicle = input("Enter vehicle type (motorcycle/car/bus): ").lower()
hours = int(input("Enter parking hours: "))

if vehicle == "motorcycle":
    first = 1
    additional = 0.5
elif vehicle == "car":
    first = 2
    additional = 1
elif vehicle == "bus":
    first = 3
    additional = 2
else:
    print("Invalid vehicle type")
    exit()

if hours <= 1:
    fee = first
else:
    fee = first + (hours - 1) * additional

print("Parking fee: $", fee)