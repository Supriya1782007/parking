def calculate_parking_fee(vehicle_type, hours):
    rates = {
        "two-wheeler": 20,
        "four-wheeler": 50,
        "heavy vehicle": 100
    }

    vehicle_type = vehicle_type.lower()

    if vehicle_type in rates:
        fee = rates[vehicle_type] * hours
        return fee
    else:
        return None


vehicle_type = input("Enter vehicle type (two-wheeler/four-wheeler/heavy vehicle): ")
hours = int(input("Enter parking duration in hours: "))

fee = calculate_parking_fee(vehicle_type, hours)

if fee is not None:
    print("\n--- Parking Details ---")
    print("Vehicle Type:", vehicle_type)
    print("Parking Duration:", hours, "hours")
    print("Total Parking Fee: Rs.", fee)
else:
    print("Invalid vehicle types")
