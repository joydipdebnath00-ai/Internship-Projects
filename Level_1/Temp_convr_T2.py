Temp = float(input("↪ Enter a temperature value for convert -> "))
unit = input("Is this in (C)elsius or (F)ahrenheit? -> ").strip().upper()

if unit == "C":
            # Formula to convert Celsius to Fahrenheit: F = (C * 9/5) + 32
    fahrenheit = (Temp * 9/5) + 32
    print(f"{Temp}°C is equal to -> {fahrenheit:.2f}°F")
            
elif unit == "F":
            # Formula to convert Fahrenheit to Celsius: C = (F - 32) * 5/9
    celsius = (Temp - 32) * 5/9
    print(f"{Temp}°F is equal to -> {celsius:.2f}°C")

else:
    print("Invalid Choice!. Please enter a valid input")