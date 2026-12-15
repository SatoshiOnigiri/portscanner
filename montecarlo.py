import random

def monte_carlo_pi(iterations):
    inside_circle = 0
    for _ in range(iterations):
        x, y = random.uniform(-1, 1), random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            inside_circle += 1
    return 4 * (inside_circle / iterations)

iterations = int(input("Anzahl der Iterationen: "))
approximated_pi = monte_carlo_pi(iterations)
print(f"Näherung von Pi: {approximated_pi}")

