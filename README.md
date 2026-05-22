# Options Pricing and Greeks Engine

A Python-based options pricing engine that prices European call and put options using the Black-Scholes model and Monte Carlo simulation. The project also computes option Greeks, estimates implied volatility, and generates sensitivity plots across volatility, time to maturity, and strike price.

## Why this project matters

This is a classic quant finance project because it combines financial math, probability, calculus, and numerical methods. It shows that you can translate mathematical models into clean, testable code and use simulations to compare theory with numerical estimates.

## Features

- Black-Scholes pricing for European calls and puts
- Monte Carlo option pricing under risk-neutral dynamics
- Implied volatility solver using Brent's method
- Analytic Greeks calculator:
  - Delta
  - Gamma
  - Theta
  - Vega
  - Rho
- Sensitivity plots:
  - Option price vs volatility
  - Option price vs time to maturity
  - Option price vs strike
  - Monte Carlo convergence vs Black-Scholes price
- CSV outputs for pricing summaries and convergence results
- Unit tests for pricing, Greeks, and implied volatility

## Project structure

```text
options-pricing-engine/
├── main.py
├── requirements.txt
├── README.md
├── outputs/
├── src/
│   └── options_engine/
│       ├── __init__.py
│       ├── black_scholes.py
│       ├── greeks.py
│       ├── implied_vol.py
│       ├── models.py
│       ├── monte_carlo.py
│       └── plots.py
└── tests/
    └── test_engine.py
```

## Setup

From inside the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the project

```bash
python main.py
```

This prints a pricing summary and generates output files inside the `outputs/` folder.

Example output:

```text
Options Pricing Engine Demo

                    metric      value
       Black-Scholes Price   8.021352
         Monte Carlo Price   7.999513
Monte Carlo Standard Error   0.041897
        Implied Volatility   0.200000
                     Delta   0.542228
                     Gamma   0.019848
               Theta Daily  -0.017749
               Vega per 1%   0.396953
                Rho per 1%   0.444035
```

## Run tests

```bash
pytest
```

## Model explanation

The Black-Scholes model prices European options under the assumption that the underlying asset follows geometric Brownian motion. The Monte Carlo engine simulates many possible future stock prices under the risk-neutral measure, computes the option payoff for each path, discounts the average payoff back to today, and compares that simulated estimate to the closed-form Black-Scholes price.

The Greeks measure how sensitive the option price is to each input:

- Delta: sensitivity to stock price
- Gamma: sensitivity of delta to stock price
- Theta: sensitivity to time decay
- Vega: sensitivity to volatility
- Rho: sensitivity to interest rates

## Possible future improvements

- Add American option pricing using binomial trees
- Add finite-difference Greeks as a comparison to current analytic Greeks
- Add a Streamlit dashboard
- Add real market option chain data
