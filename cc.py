print("     CURRENCY CONVERTER")
print("Welcome to Currency Converter")
while True:
    print("\nAvailable Conversions:")
    print("1. INR to USD")
    print("2. USD to INR")
    print("3. INR to EUR")
    print("4. EUR to INR")
    print("5. Exit")
    choice = int(input("\nEnter your choice: "))
    if choice == 5:
        print("\nThank You For Using Currency Converter!")
        print("Have a great day")
        break
    amount = float(input("Enter amount: "))
    if amount < 0:
        print("Amount cannot be negative.")
    elif choice == 1:
        result = amount / 85
        print("\n---- Conversion Result ----")
        print("Original Amount:", amount, "INR")
        print("Converted Amount:", round(result, 2), "USD")
    elif choice == 2:
        result = amount * 85
        print("\n---- Conversion Result ----")
        print("Original Amount:", amount, "USD")
        print("Converted Amount:", round(result, 2), "INR")
    elif choice == 3:
        result = amount / 100
        print("\n---- Conversion Result ----")
        print("Original Amount:", amount, "INR")
        print("Converted Amount:", round(result, 2), "EUR")
    elif choice == 4:
        result = amount * 100
        print("\n---- Conversion Result ----")
        print("Original Amount:", amount, "EUR")
        print("Converted Amount:", round(result, 2), "INR")
    else:
        print("\nInvalid choice!")
        print("Please select a number between 1 and 5.")
    print("\n1. Convert Again")
    print("2. Exit")
    again = int(input("Enter your choice: "))
    if again == 2:
        print("\nThank You for using Currency Converter")
        print("Have a great day!")
        break
    elif again == 1:
        print("\nStarting a new conversion.")
    else:
        print("\nInvalid choice. Program will continue.")
