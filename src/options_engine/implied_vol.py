from __future__ import annotations

from dataclasses import replace

from scipy.optimize import brentq

from .black_scholes import black_scholes_price
from .models import OptionParams


def implied_volatility(
    market_price: float,
    params: OptionParams,
    low: float = 1e-6,
    high: float = 5.0,
) -> float:
    """Solve for implied volatility using Brent's root-finding method."""
    if market_price <= 0:
        raise ValueError("market_price must be positive")

    base = replace(params, volatility=max(params.volatility, low))
    base.validate()

    def objective(vol: float) -> float:
        test_params = replace(base, volatility=vol)
        return black_scholes_price(test_params) - market_price

    low_value = objective(low)
    high_value = objective(high)

    if low_value * high_value > 0:
        raise ValueError(
            "Could not bracket implied volatility. Check whether the market price is realistic."
        )

    return float(brentq(objective, low, high, xtol=1e-10, maxiter=200))
