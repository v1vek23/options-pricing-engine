from __future__ import annotations

import math

import numpy as np

from .models import OptionParams


def monte_carlo_price(
    params: OptionParams,
    simulations: int = 100_000,
    seed: int | None = 42,
) -> dict[str, float]:
    """Price a European option using risk-neutral Monte Carlo simulation."""
    params.validate()
    if simulations <= 1:
        raise ValueError("simulations must be greater than 1")

    rng = np.random.default_rng(seed)

    s = params.spot
    k = params.strike
    t = params.maturity
    r = params.risk_free_rate
    q = params.dividend_yield
    sigma = params.volatility

    z = rng.standard_normal(simulations)
    terminal_prices = s * np.exp((r - q - 0.5 * sigma**2) * t + sigma * math.sqrt(t) * z)

    if params.option_type == "call":
        payoffs = np.maximum(terminal_prices - k, 0.0)
    else:
        payoffs = np.maximum(k - terminal_prices, 0.0)

    discounted_payoffs = math.exp(-r * t) * payoffs
    estimate = float(np.mean(discounted_payoffs))
    standard_error = float(np.std(discounted_payoffs, ddof=1) / math.sqrt(simulations))

    return {
        "price": estimate,
        "standard_error": standard_error,
        "confidence_low_95": estimate - 1.96 * standard_error,
        "confidence_high_95": estimate + 1.96 * standard_error,
        "simulations": simulations,
    }
