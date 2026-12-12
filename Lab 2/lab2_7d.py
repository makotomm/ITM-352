def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * (5 / 9)

# Tests
print(f_to_c(32))   # expect 0.0
print(f_to_c(212))  # expect 100.0
print(f_to_c(-40))  # expect -40.0

temp_f = float(input("Enter a temperature in Fahrenheit: "))
print(f"{temp_f}°F is {f_to_c(temp_f)}°C")