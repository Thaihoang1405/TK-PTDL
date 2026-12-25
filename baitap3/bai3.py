import random

n = random.randint(-999, 999)
abs_n = abs(n)

if 10 <= abs_n <= 99:
    status = "two digits"
elif 100 <= abs_n <= 999:
    status = "three digits"
else:
    status = "neither two nor three digits"

print(f"Random number: {n} -> {status}")