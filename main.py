import random

make_password = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

long = int(input('How long is your password?'))
password = ''
for i in range(long):
    char = random.choice(make_password)
    password += char

print(password)
