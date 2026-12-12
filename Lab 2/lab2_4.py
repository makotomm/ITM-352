# Ask for a decimal number and convert the string to a float
user_number = float(input("Enter a decimal number between 1 and 100: "))

# Square it with the exponent operator
squared = user_number ** 2

# Round both to 2 decimal places
print(f"You entered {round(user_number, 2)}. Its square is {round(squared, 2)}.")