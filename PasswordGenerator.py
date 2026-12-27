import random

uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
digits = "0123456789"
special = "!@#$%^&*()-_+="

collection = uppercase + lowercase + digits + special

password = ""
for i in range(1, 9):
    password += random.choice(collection)

print(password)