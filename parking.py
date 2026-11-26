
print("PARKING MANAGEMENT SYSTEM")

vehicle_number = input("Enter vehicle number: ")
vehicle_type = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy vehicle): ")
hours = int(input("Enter parking duration in hours: "))

if vehicle_type.lower() == "two-wheeler":
    rate = 20
elif vehicle_type.lower() == "four-wheeler":
    rate = 50
elif vehicle_type.lower() == "heavy vehicle":
    rate = 100
else:
    print("Invalid vehicle type")
    exit()

total_fee = rate * hours

print("\n--- PARKING DETAILS ---")
print("Vehicle Number:", vehicle_number)
print("Vehicle Type:", vehicle_type)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", total_fee)

