def attempt1():
    import scipy.integrate as integrate
    import numpy as np
    def f(x):
        return x**2

    # Integrate the function from a=0 to b=1
    result, error = integrate.quad(f, 0, 1)

    print(f"The integral result is: {result}")
    print(f"The estimated error is: {error}")
#attempt1

def attempt2():
    import numpy as np
    import matplotlib.pyplot as plt
    from scipy.integrate import quad

    # 1. Define the integrand with an extra parameter 'a'
    def integrand(x, a):
        return np.exp(-a * x)

    # 2. Create an array of different 'a' values using NumPy
    a_values = np.linspace(0.5, 5.0, 20)

    # 3. Solve for each 'a' and store results/errors
    results = []
    errors = []

    for a in a_values:
        res, err = quad(integrand, 0, 1, args=(a,))
        results.append(res)
        errors.append(err)

    # Convert lists to NumPy arrays for easy plotting
    results = np.array(results)
    errors = np.array(errors)

    # 4. Create the plot with error bars
    plt.figure(figsize=(8, 5))
    plt.errorbar(a_values, results, yerr=errors, fmt='o', capsize=4,
                 ecolor='red', label='Integral Result ± Error')

    plt.xlabel('Parameter (a)')
    plt.ylabel('Integral Value')
    plt.title('Integration Solutions with Numerical Error Bars')
    plt.legend()
    plt.grid(True)
    plt.show()
attempt2()
