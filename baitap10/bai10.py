import random

low, high = 10, 150

# Random an integer in range [10, 150]
n = random.randint(low, high)

# Normalize into [0, 1]
normalized = (n - low) / (high - low)

print(f"Random number: {n}")
print(f"Normalized value: {normalized:.4f}")