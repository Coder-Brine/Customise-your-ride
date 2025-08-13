print("Welcome to the Ride Selector!")
print("Choose your ride type:")
print("1. Bike")
print("2. Car")

main_choice = input("Enter 1 for Bike or 2 for Car: ")

if main_choice == "1":
    print("\n--- Bike Categories ---")
    print("1. Sports Bike")
    print("2. Cruiser Bike")
    sub_choice = input("Enter 1 for Sports or 2 for Cruiser: ")

    if sub_choice == "1" or "Sports" or "sports":
        print("\nYou selected: Sports Bike 🏍️")
    elif sub_choice == "2" or "Cruiser" or "cruiser":
        print("\nYou selected: Cruiser Bike 🛵")
    else:
        print("\nInvalid choice for bike category.")

elif main_choice == "2":
    print("\n--- Car Categories ---")
    print("1. Sedan")
    print("2. SUV")
    sub_choice = input("Enter 1 for Sedan or 2 for SUV: ")

    if sub_choice == "1" or "Sedan" or "sedan":
        print("\nYou selected: Sedan 🚗")
    elif sub_choice == "2" or "SUV" or "suv":
        print("\nYou selected: SUV 🚙")
    else:
        print("\nInvalid choice for car category.")

else:
    print("\nInvalid main category choice.")
