from __future__ import annotations

import math

from scipy.stats import norm

from .black_scholes import d1, d2
from .models import OptionParams


def analytic_greeks(params: OptionParams) -> dict[str, float]:
    """Compute analytic Black-Scholes Greeks.

    theta is returned per year.
    vega is returned per 1.00 change in volatility, not per 1% vol point.
    rho is returned per 1.00 change in the risk-free rate, not per 1 bp.
    """
    params.validate()

    s = params.spot
    k = params.strike
    t = params.maturity
    r = params.risk_free_rate
    q = params.dividend_yield
    sigma = params.volatility

    first = d1(params)
    second = d2(params)

    pdf_d1 = norm.pdf(first)
    exp_qt = math.exp(-q * t)
    exp_rt = math.exp(-r * t)

    gamma = exp_qt * pdf_d1 / (s * sigma * math.sqrt(t))
    vega = s * exp_qt * pdf_d1 * math.sqrt(t)

    if params.option_type == "call":
        delta = exp_qt * norm.cdf(first)
        theta = (
            -(s * exp_qt * pdf_d1 * sigma) / (2 * math.sqrt(t))
            - r * k * exp_rt * norm.cdf(second)
            + q * s * exp_qt * norm.cdf(first)
        )
        rho = k * t * exp_rt * norm.cdf(second)
    else:
        delta = exp_qt * (norm.cdf(first) - 1)
        theta = (
            -(s * exp_qt * pdf_d1 * sigma) / (2 * math.sqrt(t))
            + r * k * exp_rt * norm.cdf(-second)
            - q * s * exp_qt * norm.cdf(-first)
        )
        rho = -k * t * exp_rt * norm.cdf(-second)

    return {
        "delta": delta,
        "gamma": gamma,
        "theta_annual": theta,
        "theta_daily": theta / 365,
        "vega": vega,
        "vega_per_1pct": vega / 100,
        "rho": rho,
        "rho_per_1pct": rho / 100,
    }
