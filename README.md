# Gompertz Model Fitting

This project implements parameter estimation for the Gompertz growth model using Maximum Likelihood Estimation (MLE) and Non-linear Least Squares optimization methods. It analyzes nonlinear growth patterns across diverse scientific domains including biology, epidemiology, economics, and technology adoption while comparing statistical approaches for precise parameter estimation and rigorous empirical model validation.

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

Designed for research purposes in statistical modeling and parameter estimation techniques. Penn State University (PSU), IST 557 Data Mining. Fall 2025.