# Step 1: Take user input
full_name = input("Enter your full name: ").strip().title()  # Capitalize first letter of each word
age = input("Enter your age: ").strip()
favorite_quote = input("Enter your favorite quote: ").strip().upper()  # Convert quote to uppercase

# Step 2: Ensure age is a string (optional if input is string)
age = str(age)

# Step 3: Display formatted output
profile = f"""
User Profile:
-------------------------
Name           : {full_name}
Age            : {age}
Favorite Quote : "{favorite_quote}"
"""

print(profile)
