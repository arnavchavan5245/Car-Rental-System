#1) section 1
fleet = []
DISCOUNT_KMS = 500
DISCOUNT_RATE = 10   # 10% discount on distance charge for 500 km or more
DRIVER_FEE = 1000    # Flat Rs. 1000 charge if driver is needed (excludes meals charge)

# 2) NUMBER OF VEHICLES
print("===== STEP 1: FLEET SIZE =====")
num_vehicles = int(input("1) Enter total number of vehicles: "))

# 3) WHICH VEHICLES (5 Seater, 7 Seater, Mini Bus)
print("\n===== STEP 2: SELECT VEHICLE TYPES =====")
for i in range(num_vehicles):
    while True:
        v_choice = input(f"Vehicle {i + 1} - Enter type (5 for 5-Seater, 7 for 7-Seater, M for Mini Bus): ").strip().upper()
        if v_choice == "5":
            fleet.append(["5-Seater Car", 10, "Available", "", "", 0, "No"])
            break
        elif v_choice == "7":
            fleet.append(["7-Seater Car", 18, "Available", "", "", 0, "No"])
            break
        elif v_choice == "M":
            fleet.append(["Mini Bus", 30, "Available", "", "", 0, "No"])
            break
        else:
            print("Invalid input! Please enter 5, 7, or M.")

print("\nVehicles added to fleet successfully!")

# 4) BOOKING OF VEHICLES & 5) PERSONAL DETAILS
print("\n===== STEP 3 & 4: BOOKING & PERSONAL DETAILS =====")
for i, vehicle in enumerate(fleet):
    print(f"\n--- Vehicle {i + 1}: {vehicle[0]} (Rate: Rs. {vehicle[1]}/km) ---")
    while True:
        book = input("Do you want to book this vehicle? (Y/N): ").strip().upper()
        if book == "Y":
            cust_name = input("Enter Customer Name: ").strip()
            cust_phone = input("Enter Customer Mobile Number: ").strip()
            kms = float(input("Enter Total Distance (in km): "))

            while True:
                need_driver = input(f"Do you need a driver? (+Rs. {DRIVER_FEE}, excludes meals charge) (Y/N): ").strip().upper()
                if need_driver == "Y":
                    driver_status = "Yes"
                    break
                elif need_driver == "N":
                    driver_status = "No"
                    break
                else:
                    print("Invalid input! Enter Y or N.")

            vehicle[2] = "Booked"
            vehicle[3] = cust_name
            vehicle[4] = cust_phone
            vehicle[5] = kms
            vehicle[6] = driver_status
            print(f"{vehicle[0]} booked for {cust_name}!")
            break
        elif book == "N":
            print(f"{vehicle[0]} kept Available.")
            break
        else:
            print("Invalid input! Enter Y or N.")

#6) AUTOMATIC OUTPUT: BILLING & FULL REPORT
print("\n===== RENTAL BILL SUMMARY =====")
for i, vehicle in enumerate(fleet):
    if vehicle[2] == "Booked":
        base_bill = vehicle[1] * vehicle[5]
        discount = (base_bill * DISCOUNT_RATE) / 100 if vehicle[5] >= DISCOUNT_KMS else 0
        driver_charge = DRIVER_FEE if vehicle[6] == "Yes" else 0
        final_bill = (base_bill - discount) + driver_charge
        driver_note = "Yes (excludes meals charge)" if vehicle[6] == "Yes" else "No"
        print(f"Vehicle {i + 1} ({vehicle[0]}) | Customer: {vehicle[3]} | Driver: {driver_note} -> Total Bill: Rs. {round(final_bill, 2)}")

print("\n========== FULL CAR RENTAL REPORT ==========")
for i, vehicle in enumerate(fleet):
    base_bill = vehicle[1] * vehicle[5]
    discount = (base_bill * DISCOUNT_RATE) / 100 if vehicle[5] >= DISCOUNT_KMS else 0
    driver_charge = DRIVER_FEE if vehicle[6] == "Yes" else 0
    final_bill = (base_bill - discount) + driver_charge

    print(f"Vehicle No.   : {i + 1}")
    print(f"Vehicle Type  : {vehicle[0]} (Rs. {vehicle[1]}/km)")
    print(f"Status        : {vehicle[2]}")
    if vehicle[2] == "Booked":
        driver_info = f"Yes (Rs. {driver_charge}, excludes meals charge)" if vehicle[6] == "Yes" else "No (Rs. 0)"
        print(f"Customer Name : {vehicle[3]}")
        print(f"Mobile Number : {vehicle[4]}")
        print(f"Distance      : {vehicle[5]} km")
        print(f"Driver Needed : {driver_info}")
        print(f"Discount      : Rs. {round(discount, 2)}")
        print(f"Final Bill    : Rs. {round(final_bill, 2)}")
    print("--------------------------------------------")
