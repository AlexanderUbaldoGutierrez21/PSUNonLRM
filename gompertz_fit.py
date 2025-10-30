import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# DEFINE THE GOMPERTZ MODEL FUNCTION 
def gompertz_model(x, a, b, c):
    """The Gompertz function: y = a * exp(-b * exp(-c * x))"""
    return a * np.exp(-b * np.exp(-c * x))

# SIMULATED DATA TO RESEMBLE THE FIGURE 
x_data = np.linspace(0, 100, 100)
true_a, true_b, true_c = 10.0, 5.0, 0.08
y_true = gompertz_model(x_data, true_a, true_b, true_c)
np.random.seed(42)
noise = np.random.normal(0, 1.0, len(x_data))
y_data = y_true + noise

# PERFORM NON LINEAR LEAST SQUARES OPTIMIZATION 
initial_guess = [12.0, 4.0, 0.1]
try:
    # CURVE FIT MINIMIZES THE SUM OF SQUARED ERRORS (SEE) 
    params_est, pcov = curve_fit(gompertz_model, x_data, y_data, p0=initial_guess, maxfev=5000)

    a_est, b_est, c_est = params_est

    # CALCULATE THE FITTED CURVE FOR PLOTTING 
    y_fit = gompertz_model(x_data, a_est, b_est, c_est)

    # MLE ESTIMATE FOR NOISE VARIANCE 
    N = len(y_data)
    residuals = y_data - y_fit
    sse = np.sum(residuals**2)
    sigma_sq_mle = sse / N
    sigma_mle = np.sqrt(sigma_sq_mle)

    print(f"Least Squares / MLE Estimates:")
    print(f"a: {a_est:.4f}")
    print(f"b: {b_est:.4f}")
    print(f"c: {c_est:.4f}")
    print(f"Noise Std. Dev. (sigma_MLE): {sigma_mle:.4f}")

    # PLOTTING CODE 

except RuntimeError as e:
    print(f"Optimization failed: {e}")