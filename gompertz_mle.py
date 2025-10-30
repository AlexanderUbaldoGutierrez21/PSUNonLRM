import numpy as np
from scipy.optimize import minimize

# DEFINE THE GOMPERTZ MODEL FUNCTION 
def gompertz_model(x, a, b, c):
    """The Gompertz function: y = a * exp(-b * exp(-c * x))"""
    return a * np.exp(-b * np.exp(-c * x))

# SIMULATE DATA (TO RESEMBLE THE FIGURE)
x_data = np.linspace(0, 100, 100)
true_a, true_b, true_c = 10.0, 5.0, 0.08
y_true = gompertz_model(x_data, true_a, true_b, true_c)
np.random.seed(42)
noise = np.random.normal(0, 1.0, len(x_data))
y_data = y_true + noise

N = len(x_data)

def neg_log_likelihood(params, x, y, N):
    """Negative Log-Likelihood function to minimize."""
    a, b, c, sigma_sq = params[0], params[1], params[2], params[3]

    if sigma_sq <= 1e-6: 
        return np.inf

    y_pred = gompertz_model(x, a, b, c)
    residuals = y - y_pred

    # NLL (EXCLUDING CONSTANT -N/2 * LOG(2*PI))
    nll = (N / 2) * np.log(sigma_sq) + (1 / (2 * sigma_sq)) * np.sum(residuals**2)
    return nll

# INITIAL GUESS: [A, B, C, SIGMA_SQ]
initial_guess_mle = [10.0, 5.0, 0.1, 1.0]

# BOUND TO ENSURE PARAMETERS ARE NON-NEGATIVE 
bounds = [(0.0, None), (0.0, None), (0.0, None), (0.001, None)]

# PERFORM THE MINIMIZATION 
result = minimize(neg_log_likelihood, initial_guess_mle,
                  args=(x_data, y_data, N), method='L-BFGS-B', bounds=bounds)

# THE MLE ESTIMATES ARE IN RESULT.X
a_mle, b_mle, c_mle, sigma_sq_mle = result.x

print(f"MLE Estimates:")
print(f"a: {a_mle:.4f}")
print(f"b: {b_mle:.4f}")
print(f"c: {c_mle:.4f}")
print(f"sigma_sq: {sigma_sq_mle:.4f}")
print(f"sigma: {np.sqrt(sigma_sq_mle):.4f}")
print(f"Optimization success: {result.success}")
print(f"Message: {result.message}")