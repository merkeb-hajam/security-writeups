import string

password = input("Enter your password: ")
problems = []
has_digit = ""
has_upper = ""
has_symbol = ""
has_lower = ""

if len(password) < 8:
    problems.append("Too short")
    
    
for letter in password:
    if letter.isdigit():
        has_digit += str(letter)
    if letter.isupper():
        has_upper += letter
    if letter.islower():
        has_lower += letter
    if letter in string.punctuation:
        has_symbol += letter
        
        
if not has_digit:
    problems.append("Add a number")
if not has_upper:
    problems.append("Add at least one uppercase")
if not has_lower:
    problems.append("Add at least one lowercase")
if not has_symbol:
    problems.append("Add at least one symbol")

    
if not problems:
    print("OK")
else:
    print("\n".join(problems))