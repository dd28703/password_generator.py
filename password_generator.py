import random
import string
print("------PASSWORD GENERATOR------")
len=int(input("Enter The Password Length:"))
char=string.ascii_letters+string.digits+string.punctuation
password=""
for i in range(len):
    password+=random.choice(char)
print("Generated Password:",password)
input("Press Enter to exit...")
