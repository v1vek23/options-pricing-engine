from __future__ import annotations

import math

from scipy.stats import norm

from .models import OptionParams


def d1(params: OptionParams) -> float:
    params.validate()
    s = params.spot
    k = params.strike
    t = params.maturity
    r = params.risk_free_rate
    q = params.dividend_yield
    sigma = params.volatility

    return (math.log(s / k) + (r - q + 0.5 * sigma**2) * t) / (sigma * math.sqrt(t))


def d2(params: OptionParams) -> float:
    return d1(params) - params.volatility * math.sqrt(params.maturity)


def black_scholes_price(params: OptionParams) -> float:
    """Return the Black-Scholes price for a European call or put."""
    params.validate()

    s = params.spot
    k = params.strike
    t = params.maturity
    r = params.risk_free_rate
    q = params.dividend_yield

    first = d1(params)
    second = d2(params)

    discounted_spot = s * math.exp(-q * t)
    discounted_strike = k * math.exp(-r * t)

    if params.option_type == "call":
        return discounted_spot * norm.cdf(first) - discounted_strike * norm.cdf(second)

    return discounted_strike * norm.cdf(-second) - discounted_spot * norm.cdf(-first)
