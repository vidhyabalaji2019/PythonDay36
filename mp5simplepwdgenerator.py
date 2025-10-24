# Step 1: Take user input
first_name = input("Enter your first name: ").strip()
last_name = input("Enter your last name: ").strip()
keyword = input("Enter a secret keyword: ").strip()

# Step 2: String slicing
first_three = first_name[:3]           # First 3 letters of first name
last_three = last_name[-3:]            # Last 3 letters of last name
reversed_keyword = keyword[::-1]       # Reverse the keyword

# Step 3: Concatenate and mix case
# Alternate upper/lower case for fun
combined = first_three + last_three + reversed_keyword
password = ''.join([char.upper() if i % 2 == 0 else char.lower() for i, char in enumerate(combined)])

# Step 4: Display the generated password
print("\n🔐 Your Generated Password 🔐")
print("----------------------------")
print(password)
print("----------------------------")
