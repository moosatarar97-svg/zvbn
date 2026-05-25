import random
import string

# 1st STEP : JUST Ask user for password length
length = int(input("pleae Enter password length: "))

# 2nd STEP NOW Combine lowercase + uppercase + and numbers
characters = string.ascii_lowercase + string.ascii_uppercase + string.digits

# 3rd STEP: FINALY Generating random password
password = "".join(random.choice(characters) for i in range(length))

print("Your random password is:", password)
