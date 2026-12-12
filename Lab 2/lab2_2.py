# Ask for birth year and turn it into an int
birth_year = int(input("Enter the year you were born (4 digits): "))
current_year = 2026

# Age = current year minus birth year
age = current_year - birth_year

print(f"You entered {birth_year}. You are about {age} years old.")