def temperature_convert():
    print("Welcome To The temperature Converter!")
    
    while True:
        choice = input("Do you want to convert from celsius to fahrenheit (C) or Fahrenheit to celsius (F): ").upper()
        
        if choice not in ['C', 'F']:
            print("Please Choice valid inputs (C or F)")
            continue
            
        try:
            temp = float(input("Enter Temperature: "))
        except ValueError: 
            print("Please Enter a valid number")
            continue 

        if choice == 'C':
            converted = temp * (9/5) + 32
            print(f"✅ Result: {temp}°C equal {converted:.2f}°F")
        else:
            converted = (temp - 32) * (5/9)
            print(f"✅ Result: {temp}°F equal {converted:.2f}°C")
            
        again = input("Would You like to perform another conversion? (Y/N): ").upper()
        if again != 'Y':
            print("Thank you for using the temperature converter. !")
            break


temperature_convert()