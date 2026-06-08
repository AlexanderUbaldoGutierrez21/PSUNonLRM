# Gompertz Model Fitting

This project implements parameter estimation for the Gompertz growth model using Maximum Likelihood Estimation (MLE) and Non-linear Least Squares optimization methods to analyze nonlinear growth patterns.

## Capabilities

- **Gompertz Model Implementation**: Defines the Gompertz function `y = a * exp(-b * exp(-c * x))` for modeling growth phenomena
- **Parameter Estimation**: Fits model parameters (a, b, c) to observed data using two optimization approaches
- **MLE Variance Estimation**: Estimates noise variance (σ²) alongside model parameters
- **Synthetic Data Generation**: Creates simulated Gompertz curves with configurable noise for testing and validation

## Usage

### Terminal MAC Run Script

```bash
python3 gompertz_mle.py
```

```bash
python3 gompertz_fit.py
```

## Use Cases

### Growth Modeling
- Modeling population growth in biology and ecology
- Analyzing technology adoption curves
- Fitting survival analysis data

### Parameter Estimation Comparison
- Compare MLE vs Least Squares fitting approaches
- Evaluate optimization method performance
- Validate parameter recovery accuracy

## Research Purposes

This project was developed as part of the IST 557 Data Mining course at Penn State University (PSU) during the Fall 2025 semester. The primary research objective is to explore and compare Maximum Likelihood Estimation (MLE) and Non-linear Least Squares (NLS) methods for fitting the Gompertz growth model to empirical data. The Gompertz model, characterized by its S-shaped curve, is widely used in biology, epidemiology, economics, and technology forecasting to describe growth processes that exhibit an initial slow start, rapid acceleration, and eventual saturation.

Through this implementation, students and researchers investigate the mathematical foundations of parameter estimation, examine the behavior of iterative optimization algorithms under bounded constraints, and assess the robustness of parameter recovery in the presence of noise. The project emphasizes practical applications of data mining techniques, including model selection, goodness-of-fit evaluation, and the interpretation of statistical outputs such as parameter standard errors and confidence intervals. By working with synthetic data that mimics real-world growth patterns, this project bridges theoretical statistical concepts with hands-on computational practice, fostering a deeper understanding of how non-linear models capture complex phenomena in scientific and industrial domains.