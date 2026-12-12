# Project: City Vehicle Rental System

## Problem statement

A small shop rents out **cars** and **bikes**. Build a console program to manage its vehicles, customers and rentals.

**Vehicles**

- Every vehicle has a `vehicle_id`, `brand`, `daily_rate` and `is_available`.
- The daily rate must always be greater than 0, even if someone tries to change it later.
- A vehicle's availability should change only when it is rented or returned. Nobody should be able to flip it directly.
- Every vehicle can show its information with `display_details()` and give a bill with `calculate_rent(days)`.
- The shop never rents "just a vehicle". It is always a specific kind, and each kind has its own billing rule.

**Cars and bikes**

- A car also has `seats`. Its bill is daily rate × days, plus a flat ₹500 insurance fee.
- A bike also has `helmet_included`. Its bill is daily rate × days, with 10% off if rented for more than 5 days.

**Customers**

- A customer has a `customer_id`, `name`, `license_number` and `rented_vehicle`.
- The full license number is sensitive. Other parts of the program may see only its last 4 characters.
- A customer can hold only one vehicle at a time.

**Rental shop**

- The shop keeps a collection of vehicles and supports `add_vehicle()`, `show_available()`, `rent_vehicle(customer, vehicle_id, days)` and `return_vehicle(customer)`.
- Renting fails with a clear message if the vehicle doesn't exist or isn't available, the customer already has one, or days is less than 1.
- A bill can be calculated with or without a coupon. The code `SAVE100` takes ₹100 off.

**Check your answers**

| Case | Expected bill |
|---|---|
| Car at ₹2000/day, 3 days | ₹6500 |
| Bike at ₹500/day, 6 days | ₹2700 |
| Same bike with `SAVE100` | ₹2600 |

