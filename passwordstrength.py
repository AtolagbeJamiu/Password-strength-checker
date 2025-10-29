password = input("Enter your password: ")

# start with score 0
score = 0

# check for password length
if len(password) >= 8:
    score += 1

# check for lowercase letters
if any(letter.islower() for letter in password):
    score += 1

# check for uppercase letters
if any(letter.isupper() for letter in password):
    score += 1

# check for numbers
if any(letter.isdigit() for letter in password):
    score += 1

# check for special characters
if any(letter in "!@#$%^&*()_+=-" for letter in password):
    score += 1

# decide the strength
if score <= 2:
    print("Your password is Weak ")
elif score == 3 or score == 4:
    print("Your password is Moderate ")
else:
    print("Your password is Strong ")
