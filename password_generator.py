# Random Password Generator
# Developed by: Bharani Vankamaddi

import random
import string

print("===== Random Password Generator =====")

# Get password length from the user
length = int(input("Enter password length: "))

# Characters used for password generation
characters = string.ascii_letters + string.digits + string.punctuation

# Generate the password
password = ''.join(random.choice(characters) for _ in range(length))

# Display the generated password
print("\nGenerated Password:")
print(password)