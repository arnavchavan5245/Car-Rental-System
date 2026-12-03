# Car Rental Management System (Python)

A simple command-line program that manages a car rental fleet. It lets you
build a fleet, book vehicles, record customer details, and automatically
generate bills and a full rental report.

## Features

- Create a fleet of any size by choosing vehicle types
- Three vehicle types with per-km rates:
  | Vehicle        | Rate (Rs./km) |
  |----------------|---------------|
  | 5-Seater Car   | 10            |
  | 7-Seater Car   | 18            |
  | Mini Bus       | 30            |
- Book vehicles with customer name, mobile number, and distance
- Optional driver at a flat Rs. 1000 (meals charge not included)
- 10% discount on the distance charge for trips of 500 km or more
- Input validation for vehicle type and Y/N choices
- Automatic bill summary and full rental report

## How Billing Works

```
Base Bill  = Rate per km x Distance
Discount   = 10% of Base Bill (only if distance >= 500 km)
Final Bill = (Base Bill - Discount) + Driver Fee (if driver needed)
```

## Program Flow

1. Enter the total number of vehicles
2. Select the type of each vehicle (5 / 7 / M)
3. Choose which vehicles to book and enter customer details
4. View the rental bill summary and full report

## Concepts Used

Lists, loops, conditionals, input validation, string formatting, constants

## Team
Onkar (SCFU426025), Arnav (SCFU426005), Shivraj (SCFU426006), Janhavi (SCFU426004) 
Author

Your Name
