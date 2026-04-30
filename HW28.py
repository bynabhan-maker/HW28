import random

upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower = "abcdefghijklmnopqrstuvwxyz"
nums  = "0123456789"

all_chars = upper + lower + nums
length = 12

password_list = random.sample(all_chars, length)
random.shuffle(password_list)

password = "".join(password_list)

print("              -                ")
print("   SECURE PASSWORD GENERATOR   ")
print("              -                ")
print(f"Your new password is: {password}")
print("              -                ")