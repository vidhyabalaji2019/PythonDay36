# Task 1: Create and Print a String
greeting = "Hello, Python!"
print("Task 1:")
print(greeting)  


# Task 2: Access Specific Characters in a String
s = "PythonProgramming"
first_char = s[0]
last_char = s[-1]
middle_char = s[len(s)//2]
print("Task 2:")
print("First Character:", first_char)
print("Last Character:", last_char)
print("Middle Character:", middle_char)


# Task 3: Slice a String
s2 = "Python Developer"
word1 = s2[:6]  # Python
word2 = s2[7:]  # Developer
reversed_s2 = s2[::-1]
print("Task 3:")

print("Word1:", word1)
print("Word2:", word2)
print("Reversed:", reversed_s2)


# Task 4: Try Modifying a String (String Immutability)
immutable_str = "Immutable"
# immutable_str[0] = "A"  # Uncommenting this will raise: TypeError: 'str' object does not support item assignment
print("Task 4:")

print("Strings are immutable; you cannot change individual characters directly.")


# Task 5: Delete a String
temp_str = "Temporary String"
del temp_str
# print(temp_str)  # Uncommenting this will raise: NameError: name 'temp_str' is not defined
print("Task 5:")

print("String deleted; trying to print it will raise NameError.")


# Task 6: Update a String
s3 = "Hello, World!"
updated_s3 = "Hello, " + "Python!"
print("Task 6:")

print(updated_s3)  


# Task 7: Use String Methods
s4 = "Python is Amazing!"
print("Task 7:")

print(s4.upper())                      # PYTHON IS AMAZING!
print(s4.lower())                      # python is amazing!
print(s4.title())                      # Python Is Amazing!
print(s4.replace("Amazing", "Powerful"))  # Python is Powerful!


# Task 8: Check String Properties
s5 = "Hello123"
print("Task 8:")

print("Is alphabet only?", s5.isalpha())  # False
print("Is digit only?", s5.isdigit())     # False
print("Contains letters and numbers?", any(c.isalpha() for c in s5) and any(c.isdigit() for c in s5))  # True


# Task 9: Concatenating and Repeating Strings
s6 = "Python"
s7 = "Programming"
print("Task 9:")

concatenated = s6 + " " + s7
print("Concatenated:", concatenated)
repeated = "Python! " * 5
print("Repeated:", repeated)


# Task 10: Format a String Using f-strings
print("Task 10:")

name = input("Enter your name: ").strip()
age = input("Enter your age: ").strip()
print(f"Hello, my name is {name} and I am {age} years old.")


# Task 11: Find and Replace a Word in a String
print("Task 11:")

sentence = "I love Java!"
updated_sentence = sentence.replace("Java", "Python")
print(updated_sentence)  # I love Python!


# Task 12: Count the Occurrences of a Character
print("Task 12:")

word = "banana"
count_a = word.count("a")
print(f"The letter 'a' appears {count_a} times.")  # 3


# Task 13: Reverse Words in a Sentence
print("Task 13:")

sentence2 = "Python is fun"
reversed_words = " ".join(sentence2.split()[::-1])
print(reversed_words)  # fun is Python
