# Taking input from the user
name = input("Enter Student Name: ").strip().title()
while not name:
    name = input("Name cannot be empty. Enter Student Name: ").strip().title()

age = input("Enter Age: ").strip()
while not age.isdigit():
    age = input("Invalid input. Enter Age (numbers only): ").strip()

course = input("Enter Course Name: ").strip().title()
while not course:
    course = input("Course name cannot be empty. Enter Course Name: ").strip().title()

university = input("Enter University Name: ").strip().title()
while not university:
    university = input("University name cannot be empty. Enter University Name: ").strip().title()

# Generating formatted profile
profile = f"""
🎓 Student Profile 🎓
-------------------------
Name       : {name}
Age        : {age}
Course     : {course}
University : {university}
-------------------------
💡 Note: Keep working hard and learning new things!
"""

# Printing the formatted student profile
print(profile)
