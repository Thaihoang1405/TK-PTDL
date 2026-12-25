import random

# Random an integer in range [-100, 100]
n = random.randint(-100, 100)

# Check positive or negative
if n > 0:
    sign = "positive"
elif n < 0:
    sign = "negative"
else:
    sign = "neither positive nor negative (zero)"

# Check if it has two digits
if 10 <= abs(n) <= 99:
    digits = "has two digits"
else:
    digits = "does not have two digits"

print(f"Random number: {n} -> {sign} and {digits}")