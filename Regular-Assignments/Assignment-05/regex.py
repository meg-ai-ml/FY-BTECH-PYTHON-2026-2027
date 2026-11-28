import re

# Accept string from user
text = input("Enter a string: ")

# Define regex pattern for a-z, A-Z, 0-9 matching the entire string
pattern = r"^[a-zA-Z0-9]+$"

if re.match(pattern, text):
    print("Valid: The string contains only a-z, A-Z, and 0-9.")
else:
    print("Invalid: The string contains other characters or is empty.")

