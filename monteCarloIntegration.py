import numpy as np
'''note to self-- 1 billion broke my computer but 10 million and 100 million are fine'''
def monte_carlo_integrate(func, a, b, n_samples=100000000):
    # 1. Generate N random points uniformly between a and b
    x = np.random.uniform(a, b, n_samples)

    # 2. Evaluate the function at all these random points
    y = func(x)

    # 3. The integral is approximately (average value) * (interval width)
    integral_estimate = (b - a) * np.mean(y)

    return integral_estimate


# Define the function and integration limits
f = lambda x: x ** 2
a, b = 0, 3

# Run the simulation
result = monte_carlo_integrate(f, a, b)
print(f"Monte Carlo Estimate: {result:.5f}")
# Output: Monte Carlo Estimate for 1 million pnts: 9.00514 (results vary slightly due to randomness)