# Ask for Fahrenheit and convert to float
fahrenheit = float(input("Enter a temperature in Fahrenheit: "))

# Convert to Celsius
celsius = (fahrenheit - 32) * (5 / 9)

print(f"{fahrenheit}°F is {celsius}°C")